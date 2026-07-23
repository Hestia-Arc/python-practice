 Write a Python program to say “Hello, World!”
 Handle command-line arguments using argparse
 Run tests for the code with Pytest.
 Learn about $PATH
 Use tools like YAPF and Black to format the code
 Use tools like Flake8 and Pylint to find problems in
the code
 Use the new.py program to create new programs

============================================


- write “Hello, World!” 
- work toward making a version that will greet
whichever name is passed as an argument. 
- It will also print a helpful message when
we ask for it, and 
- we’ll use tests to make sure it does everything correctly.

======================
ISSUES
==========================

1. I tried to create a new program but got the denied error.
```bash
bin/new.py 01_hello/hello.py

bash: bin/new.py: Permission denied
```

verify the permission by running
```bash
ls -l bin/new.py

-rw-rw-r-- 1 l2e l2e 5286 Jul 20 11:26 bin/new.py
```

add execute permissions using chmod
```bash
chmod +x bin/new.py
```

re-run the script
```bash
bin/new.py 01_hello/hello.py

bash: bin/new.py: Permission denied
```

another error
```bash
$ bin/new.py 01_hello/hello.py

Traceback (most recent call last):
  File "/home/l2e/Desktop/HIVES/python-practice/bin/new.py", line 194, in <module>
    main()
  File "/home/l2e/Desktop/HIVES/python-practice/bin/new.py", line 86, in main
    print(body(args), file=open(program, 'wt'), end='')
                           ^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '01_hello/hello.py'
```
issue: new.py opens the target file directly without creating missing parent directories. I’m patching it to create the directory path first and preserve current behavior.

```python
 parent = os.path.dirname(program)
    if parent:
        os.makedirs(parent, exist_ok=True)

```

solve:
Fix
Your command failed because new.py tried to open 01_hello/hello.py for writing, but the parent directory 01_hello did not exist.

I updated new.py so it now creates the parent directory before writing the file:

added:
parent = os.path.dirname(program)
os.makedirs(parent, exist_ok=True)
