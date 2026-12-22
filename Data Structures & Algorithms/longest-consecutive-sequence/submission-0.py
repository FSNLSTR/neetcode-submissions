class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # set conversion to remove dupes
        numSet = set(nums)
        maxSeqLen = 0

        # loop thru all the unique vals
        for num in numSet:
            currentSeq = 0
            # if num is a starting num
            if num - 1 not in numSet:
                currentSeq+=1
                # if num has more nums after it
                while num + currentSeq in numSet:
                    currentSeq+=1
                # if this currentSeq is longer than maxSeq
                if currentSeq > maxSeqLen:
                    maxSeqLen = currentSeq
        return maxSeqLen

