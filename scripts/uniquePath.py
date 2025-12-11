class UniquePath:
    def possiblePaths(self, row:int, col:int):
        base_row = [1] * col


        for i in range(row-1):
            new_row = [1] * col
            for j in range(col-2, -1, -1):
                new_row[j]= base_row[j] + new_row[j+1]
            base_row = new_row
        
        return base_row[0]

print(UniquePath().possiblePaths(3,7))


