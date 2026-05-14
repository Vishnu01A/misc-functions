def babylonian_sqrt(sq):
    if sq < 0:
        print("number should be positive only")
        return
    elif sq == 1:
        return 1
    else:
        # find the closest perfect square and get its root
        low, high = 1, sq
        closest_root = sq

        while low <= high:
            mid = (low + high) // 2
            mid_sq = mid * mid
            if mid_sq == sq:
                return mid
            elif mid_sq < sq:
                low = mid + 1
            else:
                high = mid - 1
            
        if abs((low * low) - sq) <= abs((high * high) - sq):
            closest_root = low
        else:
            closest_root = high
        
        # implement the iterative formula between 3-5 times. accuracy increases with number of iterations.
        for _ in range(5):
            closest_root = 0.5*(closest_root+sq/closest_root)
        
        return closest_root


# input your square
square = 2
square_root = round(babylonian_sqrt(square),8)
print(f"the square root of {square}  is {square_root}")
