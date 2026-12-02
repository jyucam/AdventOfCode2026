# Set up input text file

with open('02_input.txt', 'r') as file:
    s = file.read()

s = s.strip('\n')

dist = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

# Part 1: Find the total distance of the current instructions 

if s[0] == 'r':
    total_distance = 6
else:
    total_distance = dist[s[0]] % 6

for i in range(1, len(s)):
    if s[i] == s[i-1]:
        total_distance += 6
    else:
        total_distance += (dist[s[i]] - dist[s[i-1]])%6

print('Current distance:', total_distance)

# Part 2: Find the maximum distance by rearranging instructions 

qty = {
    'r': 0,
    'o': 0,
    'y': 0,
    'g': 0,
    'b': 0,
    'v': 0
}


for i in range(len(s)):
    qty[s[i]] += 1

c = ['r', 'v', 'b', 'g', 'y', 'o']
max_distance = 6

for i in range(len(c)):
    if qty[c[i]] > 0:
        max_distance += 6*(qty[c[i]]-1)
        if i < len(c) - 1:
            for j in range(1, len(c)):
                if qty[c[(i+j)%6]] > 0:
                    max_distance += (dist[c[(i+j)%6]] - dist[c[i]])%6
                    break

print('Maximum distance:', max_distance)
