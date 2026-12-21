from pathlib import Path

def count_squares(arr):
    n = len(arr)
    m = len(arr[0])
    nsquares =0
    for i in range(n-1):
        for cornerj in range(m-1):
            if arr[i][cornerj]!='#':
                continue
            print("new corner:", i,cornerj)
            # count regular squares
            for right_cornerj in range(cornerj+1,m):
                #print("cell:", i,k)
                if arr[i][right_cornerj]!='#':
                    continue
                dist=right_cornerj-cornerj
                if (
                    i+dist<m 
                    and arr[i+dist][right_cornerj]=='#' 
                    and arr[i+dist][cornerj]=='#'
                    ):
                    nsquares+=1
                    print ("new square:", i,cornerj,right_cornerj)
            # count tilted squares
            min_rci = i+1
            max_rci = min(n-1,i+cornerj+1)
            print("tilted ranges rci:", min_rci,max_rci-1)
            for right_corneri in range(min_rci, max_rci):
                min_rcj = max(cornerj+1, right_corneri-i)
                max_rcj = m
                print("tilted ranges rcj:", min_rcj,max_rcj-1)
                for right_cornerj in range(min_rcj, max_rcj):
                    if arr[right_corneri][right_cornerj]!='#':
                        continue
                    print("tilted right_corner candidate:", right_corneri,right_cornerj)
                    vdist=right_corneri-i
                    hdist=right_cornerj-cornerj
                    if (
                        right_corneri+hdist < n 
                        and arr[right_corneri+hdist][right_cornerj-vdist]=='#'
                        and arr[i+hdist][cornerj-vdist]=='#'
                    ):
                        nsquares+=1
                        print ("new tilted square:", i,cornerj,right_corneri,right_cornerj)
        
    print(nsquares)
    return nsquares 

#example1
print ("example1")
grid = [
    "..#..",
    ".....",
    "#...#",
    ".....",
    "..#.."
]
assert count_squares(grid) == 1

#example2
grid = [
   "#.#.#",
   ".....",
   "#.#.#",
   ".....",
   "#.#.#"
]
#assert count_squares(grid) == 5
assert count_squares(grid) == 6

#example3
grid = [
   "#######",
   "#######",
   "#######",
   "#######",
   "#######",
   "#######",
   "#######"
]
assert count_squares(grid) == 196 

#exit(0)
#main task
arr = []
input_file = Path(__file__).with_suffix('.txt')
arr = input_file.read_text(encoding="utf-8").splitlines()
count_squares(arr)
