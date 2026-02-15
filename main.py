from mcdreforged.api.all import *
from MCGit.git_wrapper import GitWrapper
import os

# 实例化封装好的 GitWrapper
# 假设我们要操作 MCDR 的根目录或者某个特定仓库目录
# 我们可以从配置文件中读取，或者默认使用当前目录
git = None

def on_load(server: PluginServerInterface, prev_module):
    global git
    # 获取 MCDR 运行所在的根目录
    repo_path = os.path.abspath('.')
    git = GitWrapper(repo_path)
    
    # 注册命令
    register_commands(server)
    
    server.logger.info("MCGit 插件已加载！可以使用 !!git 命令操作仓库")

def register_commands(server: PluginServerInterface):
    # 使用 SimpleCommandBuilder 快速构建命令树
    builder = SimpleCommandBuilder()

    # !!git status
    builder.command('!!git status', lambda src: src.reply(git.status()))
    
    # !!git add (添加所有变更)
    builder.command('!!git add', lambda src: (git.add(), src.reply("已添加所有变更 (git add -A)")))
    
    # !!git commit <message>
    builder.command('!!git commit <message>', lambda src, ctx: (
        src.reply(f"正在提交: {ctx['message']}"),
        src.reply(f"Commit 结果: {git.commit(ctx['message'])}")
    ))
    builder.arg('message', GreedyText)
    
    # !!git log
    builder.command('!!git log', lambda src: src.reply(git.log()))
    
    # !!git push
    builder.command('!!git push', lambda src: (
        src.reply("正在推送至远程仓库..."),
        src.reply(f"Push 结果: {git.push()}")
    ))

    # !!git pull
    builder.command('!!git pull', lambda src: (
        src.reply("正在从远程仓库拉取..."),
        src.reply(f"Pull 结果: {git.pull()}")
    ))

    builder.register(server)
