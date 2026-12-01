stack = []

stack.append("Safrin Plate")
stack.append("Apu's Plate")
stack.append("Papa's Plate")

print("Stack: ",stack)

removing_plate = stack.pop()
print("Removing Plate: ",removing_plate)
print("After removing plate: ",stack)

stack.pop()
print("Stack after 2nd removal: ",stack)

queue = []

queue.append("Person X")
queue.append("Person Y")
queue.append("Person Z")
queue.append("Person W")

print("Queue for ticket booking: ", queue)

queue.pop(0)
print("Ticket line after serving the 1st person: ", queue)

queue.pop(0)
print("Ticket line after serving the 2nd person: ", queue)