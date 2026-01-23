import boto3
from datetime import datetime, timedelta, timezone

# ================= CONFIG =================
REGION = "ap-south-1"
CPU_THRESHOLD = 5.0            # %
EVALUATION_HOURS = 24
ACTION = "terminate"           # "terminate" or "stop"
DRY_RUN = True                 # Set to False to actually act

REQUIRED_TAG_KEY = "AutoTerminate"
REQUIRED_TAG_VALUE = "true"

PROTECTED_TAGS = {
    "Environment": ["prod", "production"],
    "Critical": ["true"]
}
# ==========================================

ec2 = boto3.client("ec2", region_name=REGION)
cw = boto3.client("cloudwatch", region_name=REGION)


def get_instances():
    paginator = ec2.get_paginator("describe_instances")
    instances = []

    for page in paginator.paginate(
        Filters=[{"Name": "instance-state-name", "Values": ["running"]}]
    ):
        for reservation in page["Reservations"]:
            instances.extend(reservation["Instances"])

    return instances


def tags_to_dict(tags):
    return {t["Key"]: t["Value"].lower() for t in tags or []}


def is_protected(tags):
    for key, values in PROTECTED_TAGS.items():
        if key in tags and tags[key] in values:
            return True
    return False


def is_opted_in(tags):
    return tags.get(REQUIRED_TAG_KEY, "") == REQUIRED_TAG_VALUE


def average_cpu(instance_id):
    end = datetime.now(timezone.utc)
    start = end - timedelta(hours=EVALUATION_HOURS)

    metrics = cw.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[{"Name": "InstanceId", "Value": instance_id}],
        StartTime=start,
        EndTime=end,
        Period=3600,
        Statistics=["Average"]
    )

    datapoints = metrics["Datapoints"]
    if not datapoints:
        return 0.0

    return sum(dp["Average"] for dp in datapoints) / len(datapoints)


def act(instance_id):
    if ACTION == "terminate":
        ec2.terminate_instances(InstanceIds=[instance_id], DryRun=DRY_RUN)
    else:
        ec2.stop_instances(InstanceIds=[instance_id], DryRun=DRY_RUN)


def main():
    print(f"\nDRY_RUN={DRY_RUN} | ACTION={ACTION.upper()}\n")

    for inst in get_instances():
        instance_id = inst["InstanceId"]
        tags = tags_to_dict(inst.get("Tags"))

        if is_protected(tags):
            continue

        if not is_opted_in(tags):
            continue

        avg_cpu = average_cpu(instance_id)

        if avg_cpu < CPU_THRESHOLD:
            print(f"Idle instance detected: {instance_id} | Avg CPU: {avg_cpu:.2f}%")
            act(instance_id)


if __name__ == "__main__":
    main()
