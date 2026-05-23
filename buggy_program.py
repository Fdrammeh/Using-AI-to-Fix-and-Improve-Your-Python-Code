def calculate_stats(numbers):# need a column here and its a syntax error - found myself no AI
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    
    above_average = []
    for num in numbers:
        if num > average:# need to add coulumn and its syntax error - found myself no AI
            above_average.append(num)
    
    return {
        "total": total,
        "average": average,
        "above_average": above_average,
        "above_count": len(above_average)
    }

scores = [85, 92, 78, 95, 88, 70, 93] #extra quotes on 70 type error found myself no AI
result = calculate_stats(scores)

print(f"Total: {result['total']}")
print(f"Average: {result['average']}")# average missing quot here and its a syntax error found myself no AI
print(f"Above average: {result['above_count']} scores")