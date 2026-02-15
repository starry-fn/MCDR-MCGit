from git import Repo
import os

class GitWrapper:
    def __init__(self, repo_path):
        self.repo_path = repo_path
        if not os.path.exists(os.path.join(repo_path, '.git')):
            self.repo = Repo.init(repo_path)
        else:
            self.repo = Repo(repo_path)

    def status(self):
        return self.repo.git.status()

    def add(self, files=None):
        if files is None:
            self.repo.git.add(A=True)
        else:
            self.repo.index.add(files)

    def commit(self, message):
        return self.repo.index.commit(message)

    def push(self, remote_name='origin', branch_name='master'):
        remote = self.repo.remote(name=remote_name)
        return remote.push(branch_name)

    def pull(self, remote_name='origin', branch_name='master'):
        remote = self.repo.remote(name=remote_name)
        return remote.pull(branch_name)

    def log(self):
        return self.repo.git.log()
