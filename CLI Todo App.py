import os

import click

TODO_FILE = './todo.txt'
SEPARATOR = '```'


def save_tasks(latest, tasks):
    """Write the next ID on the first line, then one 'id```task' line each."""
    with open(TODO_FILE, 'w') as f:
        f.write(str(latest) + '\n')
        for task_id, task in tasks.items():
            f.write(str(task_id) + SEPARATOR + task + '\n')


@click.group()
@click.pass_context
def todo(ctx):
    """Simple CLI Todo App"""
    ctx.ensure_object(dict)
    # todo.txt: first line contains latest ID, rest contain tasks and IDs.
    # On the first run the file does not exist yet, so start empty instead
    # of crashing; an empty file is treated the same way.
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE) as f:
            content = [line.rstrip('\n') for line in f if line.strip()]
    else:
        content = []
    if content:
        ctx.obj['LATEST'] = int(content[0])
        ctx.obj['TASKS'] = {
            line.split(SEPARATOR, 1)[0]: line.split(SEPARATOR, 1)[1]
            for line in content[1:]
            if SEPARATOR in line
        }
    else:
        ctx.obj['LATEST'] = 0
        ctx.obj['TASKS'] = {}


@todo.command()
@click.pass_context
def tasks(ctx):
    """Display tasks"""
    if ctx.obj['TASKS']:
        click.echo('YOUR TASKS\n**********')
        for i, task in ctx.obj['TASKS'].items():
            click.echo('\u2022 ' + task + ' (ID: ' + i + ')')
        click.echo('')
    else:
        click.echo('No tasks yet! Use ADD to add one.\n')


@todo.command()
@click.pass_context
@click.option('-add', '--add_task', prompt='Enter task to add')
def add(ctx, add_task):
    """Add a task"""
    if add_task:
        ctx.obj['TASKS'][str(ctx.obj['LATEST'])] = add_task
        click.echo('Added task "' + add_task + '" with ID ' + str(ctx.obj['LATEST']))
        save_tasks(ctx.obj['LATEST'] + 1, ctx.obj['TASKS'])


@todo.command()
@click.pass_context
@click.option('-fin', '--fin_taskid', prompt='Enter ID of task to finish', type=int)
def done(ctx, fin_taskid):
    """Delete a task by ID"""
    if str(fin_taskid) in ctx.obj['TASKS']:
        task = ctx.obj['TASKS'].pop(str(fin_taskid))
        click.echo('Finished and removed task "' + task + '" with id ' + str(fin_taskid))
        if ctx.obj['TASKS']:
            # Keep LATEST as the next unused ID; do not skip an ID.
            save_tasks(ctx.obj['LATEST'], ctx.obj['TASKS'])
        else:
            # Reset ID tracker to 0 if list is empty
            save_tasks(0, {})
    else:
        click.echo('Error: no task with id ' + str(fin_taskid))


if __name__ == '__main__':
    todo()
