from calculator import Calculator

def return_prev():
    with open("history.txt", "r") as f:
        ops = list(f.read().split("\n"))
        if not ops:
            return "None"
        ops.pop(-1)
        return ops[-1].replace(" ", "").split("=")[-1]

def stack_numbers(val):
    valid_ops = {'+': 1, '-':1, "×":2, "÷": 3, '%':4, '^':5}
    nums = []
    ops = []
    temp = []
    for i in val:
        if i.isdigit():
            nums.append(int(i))
            if temp:
                nums.extend(temp)
                temp = []
        elif i in valid_ops.keys():
            prev = ops[-1] if len(ops) > 0 else None
            if prev and valid_ops[prev] < valid_ops[i]:
                ops.append(i)
                continue
            elif prev and valid_ops[prev] > valid_ops[i]:
                nextt = ops.pop(-1) 
                ops.append(i)
                ops.append(nextt)
                temp = [int(nums.pop(-2)), int(nums.pop(-1))]
                continue
            ops.append(i)
        else: 
            print("Invalid keys!")
            return None, None
    return ops, nums

def generateOperation(nums, ops):
    if not nums and not ops:
        return None
    while ops:
        val = ops.pop(-1)
        try:
            y, x = nums.pop(-1), nums.pop(-1)
        except Exception as e:
            print("Not enough values!")
            return e
        match val:
            case "+":
                nums.append(Calculator.addition(x,y))
            case "-":
                nums.append(Calculator.substraction(x,y))
            case "×":
                nums.append(Calculator.multiplication(x,y))
            case "÷":
                nums.append(Calculator.division(x,y))
            case "^":
                nums.append(Calculator.exponential(x,y))
            case "%": 
                nums.append(Calculator.module(x,y))
    return nums[-1]

def main(operation):
    f = open("history.txt", "a")
    if not operation:
        return None
    
    operation = "".join(operation.split())
    ops, nums = stack_numbers(operation)
    print(ops, nums)
    result = generateOperation(nums,ops)
    print("Result:", result)
    with open("history.txt", "a") as f:
        f.write(f"{operation} = {result}\n")

    return result

