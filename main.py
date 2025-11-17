from vedo import *

repeatcount = 30
start = -5
end = 5

x_step = (end - start) / repeatcount #whitelisted

r = 2
def plugin():
    print("Which function do you want to revolve?")
    func = input()

    for x in range(repeatcount):
        f(x) #test if we can get the function to plug in

def f(x):
    return sin(x) #linear function 2x+5 for testing
    #vec[x][1] = y #plug y-values into the array

all_results = [np.array([[start + (x_step * x), f(start + (x_step * x)), 0] for x in range(repeatcount)])] #initialize list comprehention to create a 2d array


NUM_INCREMENTS = 32
angle_increment = 2*np.pi / NUM_INCREMENTS  # Change this value for different increments

rotation_mat = np.array([[1, 0, 0],  # rotate function around the x axis
                         [0, np.cos(angle_increment), -1 * np.sin(angle_increment)],
                         [0, np.sin(angle_increment), np.cos(angle_increment)]])

def transform(points):
    return np.linalg.matmul(points, rotation_mat)


for _ in range(NUM_INCREMENTS - 1):
    all_results.append(transform(all_results[-1]))

points = []

for result_arr in all_results:
    points.extend([Point([x, y, z], c='k') for x, y, z in result_arr])

#show([pt1,pt2] + points,ln1,ln2,ln3, __doc__, viewup='z', axes=dict(c='black', number_of_divisions=20, yzgrid=True),).close()
settings.use_depth_peeling = True

show(points, __doc__, viewup='z', axes=dict(c='black', number_of_divisions=20, yzgrid=True)).close()

#Entry point to the code

    #print(vec[x][1]) #We are able to get a result from the array
    #"Main" function

print(all_results[1][2][0])
#Declare main function
plugin() # this function takes in the values of a and b you want




