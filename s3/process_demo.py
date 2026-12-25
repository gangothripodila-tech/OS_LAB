import os

print("Parent PID:", os.getpid(), flush=True)

pid = os.fork()

if pid == 0:
    # Child process
    print("Child PID:", os.getpid(), ", PPID:", os.getppid(), flush=True)
    os.execlp("echo", "echo", "Child ran echo via exec")

else:
    # Parent process
    child_pid, status = os.wait()
    print("Child", child_pid, "exited with status", os.waitstatus_to_exitcode(status))
