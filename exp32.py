import hashlib
import time


class Commit:

    def __init__(self, files, parent=None, message=""):
        self.files = files.copy()
        self.parent = parent
        self.message = message
        self.timestamp = time.ctime()

        data = str(files) + self.timestamp + message
        self.id = hashlib.sha1(data.encode()).hexdigest()[:7]


class MiniGit:

    def __init__(self):

        self.staging = {}
        self.branches = {}
        self.current_branch = "main"

        initial_commit = Commit({})
        self.branches["main"] = initial_commit
        self.head = initial_commit

    # Add file
    def add(self, filename, content):

        self.staging[filename] = content
        print(filename, "added to staging")

    # Commit changes
    def commit(self, message):

        if not self.staging:
            print("Nothing to commit")
            return

        new_files = self.head.files.copy()
        new_files.update(self.staging)

        new_commit = Commit(new_files, self.head, message)

        self.head = new_commit
        self.branches[self.current_branch] = new_commit

        self.staging.clear()

        print("Committed:", new_commit.id)

    # Show commit history
    def log(self):

        node = self.head

        while node:
            print(node.id, "-", node.message, "-", node.timestamp)
            node = node.parent

    # Checkout commit
    def checkout(self, commit_id):

        node = self.head

        while node:

            if node.id == commit_id:
                self.head = node
                print("Checked out commit", commit_id)
                return

            node = node.parent

        print("Commit not found")

    # Create branch
    def branch(self, name):

        self.branches[name] = self.head
        print("Branch created:", name)

    # Switch branch
    def switch(self, name):

        if name not in self.branches:
            print("Branch not found")
            return

        self.current_branch = name
        self.head = self.branches[name]

        print("Switched to branch", name)

    # Show files in current commit
    def show_files(self):

        print("Files in current commit:")
        for f, c in self.head.files.items():
            print(f, ":", c)


git = MiniGit()

while True:

    print("\nCommands: add, commit, log, checkout, branch, switch, show, exit")

    cmd = input("Enter command: ")

    if cmd == "add":

        file = input("File name: ")
        content = input("File content: ")
        git.add(file, content)

    elif cmd == "commit":

        msg = input("Commit message: ")
        git.commit(msg)

    elif cmd == "log":

        git.log()

    elif cmd == "checkout":

        cid = input("Commit id: ")
        git.checkout(cid)

    elif cmd == "branch":

        name = input("Branch name: ")
        git.branch(name)

    elif cmd == "switch":

        name = input("Branch name: ")
        git.switch(name)

    elif cmd == "show":

        git.show_files()

    elif cmd == "exit":
        break