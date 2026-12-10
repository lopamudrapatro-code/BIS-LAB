# -*- coding: utf-8 -*-


import random
import math

def target(x):
    return x*x + x + 1

functions = ['+', '-', '*', '/']
terminals = ['x', '1', '2', '3']

arity = {'+': 2, '-': 2, '*': 2, '/': 2}

POP_SIZE = 30
HEAD = 5
TAIL = HEAD + 1
GENERATIONS = 30
MUTATION_RATE = 0.1
CROSSOVER_RATE = 0.7

LENGTH = HEAD + TAIL

def create_chromosome():
    head = [random.choice(functions + terminals)
            for _ in range(HEAD)]
    tail = [random.choice(terminals)
            for _ in range(TAIL)]
    return head + tail

population = [
    create_chromosome() for _ in range(POP_SIZE)
]

# 4. Gene expression
def express(chromosome):
    index = [0]

    def build():
        gene = chromosome[index[0]]
        index[0] += 1

        if gene in arity:
            left = build()
            right = build()
            return (gene, left, right)

        return gene

    return build()

def evaluate_tree(tree, x):
    if isinstance(tree, str):
        if tree == 'x':
            return x
        return float(tree)

    op, left, right = tree
    a = evaluate_tree(left, x)
    b = evaluate_tree(right, x)

    if op == '+':
        return a + b
    if op == '-':
        return a - b
    if op == '*':
        return a * b
    if op == '/':
        return a / b if abs(b) > 0.00001 else a

def fitness(chromosome):
    try:
        tree = express(chromosome)
        error = 0

        for x in range(-5, 6):
            predicted = evaluate_tree(tree, x)
            actual = target(x)

            if not math.isfinite(predicted):
                return float('inf')

            error += (actual - predicted) ** 2

        return error / 11

    except (ArithmeticError, OverflowError, ValueError):
        return float('inf')

def selection(population):
    candidates = random.sample(population, 3)
    return min(candidates, key=fitness)

def crossover(p1, p2):
    child = p1[:]

    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, LENGTH - 1)
        child = p1[:point] + p2[point:]

    return child

def mutation(chromosome):
    child = chromosome[:]

    for i in range(LENGTH):
        if random.random() < MUTATION_RATE:
            if i < HEAD:
                child[i] = random.choice(functions + terminals)
            else:
                child[i] = random.choice(terminals)

    return child

best = None

for generation in range(GENERATIONS):

    population.sort(key=fitness)

    if best is None or fitness(population[0]) < fitness(best):
        best = population[0][:]

    new_population = [best[:]]

    while len(new_population) < POP_SIZE:
        p1 = selection(population)
        p2 = selection(population)

        child = crossover(p1, p2)
        child = mutation(child)

        new_population.append(child)

    population = new_population

    print("Generation:", generation + 1,
          "Best Fitness:", round(fitness(best), 5))

print("\nBest Chromosome:", best)
print("Best Expression:", express(best))
print("Minimum Fitness:", fitness(best))
