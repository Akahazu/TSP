import numpy as np
import matplotlib.pyplot as plt
from matplotlib import image as mpimg

image = mpimg.imread("map.png")
plt.imshow(image)
plt.show()

city_list=np.array([[30,  172],
                    [127, 777],
                    [136, 339],
                    [216, 211],
                    [241, 112],
                    [416, 552],
                    [448,  34],
                    [513, 389],
                    [587, 104],
                    [631, 262],
                    [690, 528],
                    [710, 382],
                    [820, 422],
                    [545, 743],
                    [901, 126]])

solution = np.arange(city_list.shape[0])
city_locations = np.vstack((city_list[solution], city_list[solution[0]]))

plt.scatter(city_list[:,0],city_list[:,1])
plt.plot(city_locations[:,0],city_locations[:,1])
plt.title("Initial solution") 
plt.gca().invert_yaxis()
plt.show()

distance_calculation = lambda r,c: np.sum([np.linalg.norm(c[r[p]]-c[r[p-1]]) 
                                           for p in range(len(r))])
swap_algorithm = lambda r,i,k: np.concatenate((r[0:i],
                                               r[k:-len(r)+i-1:-1],
                                               r[k+1:len(r)]))

current_best_distance = distance_calculation(solution,city_list)

z = 0
for repeat in range(3):  
    improved = False

    for swap1 in range(1, len(solution)-2):
        for swap2 in range(swap1+1, len(solution)):

            new_solution = swap_algorithm(solution, swap1, swap2)
            new_distance = distance_calculation(new_solution, city_list)

            if new_distance < current_best_distance:
                solution = new_solution
                current_best_distance = new_distance
                improved = True
                z += 1

                xmin = np.min(city_list[:,0])
                xmax = np.max(city_list[:,0])
                ymin = np.min(city_list[:,1])
                ymax = np.max(city_list[:,1])

                pad_left   = (xmax - xmin) * 0.03
                pad_right  = (xmax - xmin) * 0.05
                pad_bottom = (ymax - ymin) * 0.02
                pad_top    = (ymax - ymin) * 0.04

                extent = [
                    xmin - pad_left,
                    xmax + pad_right,
                    ymin - pad_bottom,
                    ymax + pad_top
                ]

                plt.figure(figsize=(653/100, 549/100), dpi=100)
                plt.imshow(image, extent=extent, aspect='equal', origin='upper')

                city_x = city_list[:,0]
                city_y = ymax + ymin - city_list[:,1]

                route = np.vstack((
                    np.column_stack((city_x, city_y))[solution],
                    [city_x[solution[0]], city_y[solution[0]]]
                ))

                plt.scatter(city_x, city_y, color='red', zorder=3)
                plt.plot(route[:,0], route[:,1], linewidth=2, color='yellow', zorder=3)

                plt.xlim(extent[0], extent[1])
                plt.ylim(extent[2], extent[3])
                plt.axis("off")
                plt.title(f"Iteration {z}")
                plt.show()

    if not improved:
        break

xmin = np.min(city_list[:,0])
xmax = np.max(city_list[:,0])
ymin = np.min(city_list[:,1])
ymax = np.max(city_list[:,1])

pad_left   = (xmax - xmin) * 0.03
pad_right  = (xmax - xmin) * 0.05
pad_bottom = (ymax - ymin) * 0.02
pad_top    = (ymax - ymin) * 0.04

extent = [
    xmin - pad_left,
    xmax + pad_right,
    ymin - pad_bottom,
    ymax + pad_top
]

plt.figure(figsize=(653/100, 549/100), dpi=100)
plt.imshow(image, extent=extent, aspect='equal', origin='upper')

city_x_final = city_list[:,0]
city_y_final = ymax + ymin - city_list[:,1]

route_final = np.vstack((
    np.column_stack((city_x_final, city_y_final))[solution],
    [city_x_final[solution[0]], city_y_final[solution[0]]]
))

plt.scatter(city_x_final, city_y_final, color='red', zorder=3)

plt.plot(route_final[:,0], route_final[:,1], linewidth=2, color='yellow', zorder=3)

plt.xlim(extent[0], extent[1])
plt.ylim(extent[2], extent[3])
plt.axis("off")

plt.title("Final Solution", fontsize=16)
plt.show()

print("Best distance found:", current_best_distance)
print("Best route:", solution)
