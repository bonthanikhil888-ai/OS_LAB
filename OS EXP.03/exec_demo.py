import os
 
print("Before exec()")
os.execvp("echo", ["echo", "New program executed using exec()"])

print("This line will not be executed")