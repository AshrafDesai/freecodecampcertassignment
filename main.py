from mean_std_var import calculate

if __name__ == "__main__":
    
    numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    
    
    result = calculate(numbers)
    
    
    for key, value in result.items():
        print(f"{key}: {value}")
