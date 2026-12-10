# -*- coding: utf-8 -*-


import random

def objective(position):
    x, y = position
    return x**2 + y**2


number_of_particles = 20
iterations = 100
lower_limit = -10
upper_limit = 10
inertia = 0.7
cognitive = 1.5
social = 1.5


positions = [
    [random.uniform(lower_limit, upper_limit),
     random.uniform(lower_limit, upper_limit)]
    for _ in range(number_of_particles)
]

velocities = [
    [random.uniform(-1, 1), random.uniform(-1, 1)]
    for _ in range(number_of_particles)
]


personal_best = [position[:] for position in positions]
personal_best_value = [objective(position) for position in positions]

best_index = personal_best_value.index(min(personal_best_value))
global_best = personal_best[best_index][:]
global_best_value = personal_best_value[best_index]


for _ in range(iterations):
    for i in range(number_of_particles):
        for d in range(2):
            r1 = random.random()
            r2 = random.random()

            velocities[i][d] = (
                inertia * velocities[i][d]
                + cognitive * r1 * (personal_best[i][d] - positions[i][d])
                + social * r2 * (global_best[d] - positions[i][d])
            )

            positions[i][d] += velocities[i][d]
            positions[i][d] = max(
                lower_limit, min(upper_limit, positions[i][d])
            )

        value = objective(positions[i])

        if value < personal_best_value[i]:
            personal_best[i] = positions[i][:]
            personal_best_value[i] = value

        if value < global_best_value:
            global_best = positions[i][:]
            global_best_value = value

print("Best position:", global_best)
print("Minimum function value:", global_best_value)
