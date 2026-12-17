class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in range(0, len(operations)):
            if operations[i] == "+":
                newScore = record[len(record)-1] + record[len(record)-2]
                record.append(newScore)
            elif operations[i] == "D":
                newScore = record[len(record)-1] * 2
                record.append(newScore)
            elif operations[i] == "C":
                record.pop()
            else:
                record.append(int(operations[i]))
        
        output = 0
        for i in record:
            output += i
        return output