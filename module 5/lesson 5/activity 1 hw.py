queue = []
queue.append("Rahim")
queue.append("Karim")
print("Served:", queue.pop(0))

stack = []
stack.append("Blood Test")
stack.append("MRI")
print("Undo:", stack.pop())

print("Remaining Patients:", queue)
print("Treatment Records:", stack)