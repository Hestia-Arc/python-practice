https://github.com/kyclark/tiny_python_projects

============================================

When you’re done with this book, you should be able to
 Write and run command-line Python programs
 Handle arguments to your programs
 Write and run tests for your programs and functions
 Use Python data structures like strings, lists, and dictionaries
 Have your programs read and write text files
 Use regular expressions to find patterns in text
 Use and control randomness to make your programs behave unpredictably

The programming techniques in each exercise are not specific to Python. Most
every language has variables, loops, functions, strings, lists, and dictionaries, as well as
ways to parameterize and test programs. After you write your solutions in Python, I
encourage you to write solutions in another language you know and compare what
parts of the different languages make it easier or harder to write your programs.


==== TEST-DRIVEN DEVELOPMENT ===
Each program you are asked to write in this book comes with tests that will tell you
when the code is working acceptably. 
- The first test in every exercise checks whether
the expected program exists. 
- The second test checks that the program will print a
help message if we ask for help. 
- After that, your program will be run with various inputs
and options.

============================================
SETTING UP YOUR ENV
==========================================

- Install python (www.python.org/downloads)
- python3 --version (to see what version of python installed)
- or use python virtually (http://repl.it)
- IDLE (start with the command 'idle3')
    The interface is called a REPL because it’s a Read-Evaluate-Print-Loop. You can get a similar too by typing 'python3' on the command line 
- IPython program is yet another “interactive Python” REPL that has many
    enhancements over IDLE and python3 
- Jupyter Notebooks, as they allow you to
    interactively run code with the added bonus that you can save a Notebook as a file and
    share all your code with other people.

============================================
INSTALLING MODULES
==========================================

- Use 'pip' module to install packages/external libs (just like npm in javascript or go module n golang)
- requirements.txt file


=========================================
CODE FORMATTERS
=========================================

The PEP 8 (Python Enhancement Proposal) document at 
www.python.org/dev/peps/pep-0008/ 

describes best practices for formatting code, and most editors will automatically apply formatting for you.

There are also command-line tools that integrate with your editor. I used YAPF (Yet
Another Python Formatter, https://github.com/google/yapf) to format every pro-
gram in the book, but another popular formatter is Black (https://github.com/psf/
black).

=========================================
CODE LINTERS
=========================================

A code linter is a tool that will report problems in your code, such as declaring a vari-
able but never using it. Two that I like are Pylint (www.pylint.org/) and Flake8
(http://flake8.pycqa.org/en/latest/), and both can find errors in your code that the
Python interpreter itself will not complain about.
In the final chapter, I will show you how to incorporate type hints into your code
that the Mypy tool (http://mypy-lang.org/) can use to find problems, such as using
text when you should be using a number.

==================================
BOILERPLATE CODE
=====================================

- standard template (author wrote a program called 'new.py' to help create new Python programs with boilerplate code that will be expected of every program)
- located in the bin directory
- at the root of this project, run

```bash
$ bin/new.py 02_crowsnest/crowsnest.py
```

- another alternative, is to copy the file template.py from the template
directory to the directory and program name you need to write. You could create the
crowsnest.py program file like so:

```bash
$ cp template/template.py 02_crowsnest/crowsnest.py
```

In Software & Web Development: Boilerplate code is a section of code that must be included in many places with little to no alteration. It acts as a foundational template (e.g., HTML5 Boilerplate) to save developers from writing basic project setups, file structures, or server connections from scratch.
