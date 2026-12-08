class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        for op in operations:
            if op == "+":
                return stack[-1] + stack[-2]

            elif op == "D":
                return (2*stack[-1])
            
            elif op == "C":
                return stack.pop(stack[-1])
            
            else:
                stack.append()
        