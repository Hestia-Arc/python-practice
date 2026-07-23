brief contents

0. Getting started: Introduction and installation guide
 
1. How to write and test a Python program
2. The crow’s nest: Working with strings
3. Going on a picnic: Working with lists
4. Jump the Five: Working with dictionaries
5. Howler: Working with files and STDOUT
6. Words count: Reading files and STDIN, iterating lists,formatting strings
7. Gashlycrumb: Looking items up in a dictionary 
8. Apples and Bananas: Find and replace
9. Dial-a-Curse: Generating random insults from lists of words
10. Telephone: Randomly mutating strings
11. Bottles of Beer Song: Writing and testing functions 
12. Ransom: Randomly capitalizing text
13. Twelve Days of Christmas: Algorithm design
14. Rhymer: Using regular expressions to create rhyming words
15. The Kentucky Friar: More regular expressions
16. The Scrambler: Randomly reordering the middles of words
17. Mad Libs: Using regular expressions
18. Gematria: Numeric encoding of text using ASCII values
19. Workout of the Day: Parsing CSV files, creating text table output
20. Password strength: Generating a secure and memorable password
21. Tic-Tac-Toe: Exploring state
22. Tic-Tac-Toe redux: An interactive version with type hints




=======================================
(mannings publications)
- powerful command-line applications in go by ricardo gerardi
- learn go with pocket-sized projects by alienor latour
- tiny python projects by ken youens-clark
- write great code series by randall hyde (A Solid Foundation in Software Engineering for Programmers)
    - understanding the machine
    - thinking low-level, writing High-Level
    - Engineering Software
    - Desiging Great Code
    - Great Coding
    - Testing, Debugging, and Quality Assurance

- how computers really work
- code craft by peter goodille
- code: the hidden language
- computer systems: a programmer's perspective
- sicp



=====================================

## Create Your First Project

Open a terminal:
```bash
mkdir ai-terminal-assistant
cd ai-terminal-assistant
```
## Create a Virtual Environment

Initialize the Virtual EnvironmentExecute the module payload to generate your isolated environment configuration inside a chosen directory name (such as .venv or myenv)
```bash
python3 -m venv .venv
```

## Activate the Workspace

Bind your active shell environment variables directly to the freshly generated Python binaries
```bash
source .venv/bin/activate
```

Upon successful execution, your terminal line prompt will display the workspace prefix
```bash
(.venv) user@ubuntu:~/my_project$
```

## Deactivate the virtual environment

```bash
deactivate
```

## To install packages in your requirements

```bash
python3 -m pip install -r requirements.txt
```

## If you are working inside a virtual environment and want to dump everything installed in it, navigate to your project root folder and execute

```bash
pip freeze > requirements.txt
```
- pip freeze: Lists all installed packages and their exact versions.
- >: Redirects that printed text output into a file instead of showing it on screen.
- requirements.txt: The target file name (it will create the file if it doesn't exist, or overwrite it if it does).

============================================

Your terminal should now look something like:
```bash
(.venv) C:\Users\Esther\ai-terminal-assistant>
```
The (.venv) indicates you're using the project's isolated Python environment.

Install a Package

Now try:
```bash
python -m pip install requests
```
Verify it:
```bash
python -m pip list
```