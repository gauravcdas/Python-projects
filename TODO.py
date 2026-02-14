import logging
from contextlib import contextmanager
import os 

#------------- Logger Module -------------
logging.basicConfig(filename='TODO.log',format='%(asctime)s %(levelname)s %(message)s')
logger=logging.getLogger()
logger.setLevel(logging.INFO)
logger.disabled=False
#------------- End of Logger Module -------------
#------------- context manager to manage the task -------------
# @contextmanager
# def f_file(name):
#     data=open(name,'r')

#     yield data

class TODO:
    def __init__(self):
        self.task=[]
    
    def task_perform(self):
        print("------Welcome to TODO list------")
        total_tasks=int(input("Enter the number of tasks you want to add: "))
        logger.info('User entered total tasks: %d', total_tasks)
        for i in range(1, total_tasks+1):
            task_name=input(f"Enter the name of task {i}: ")
            logger.info('User entered task name: %s', task_name)
            self.task.append(task_name)
            
        print(f"Today's tasks are: {self.task}\n")
        while True:
            operation = input("Enter 1-Add\n2-Update\n3-Delete\n4-Exit\n")
            if operation == '1':
                new_task = input("Enter the name of the new task: ")
                logger.info('User entered new task name: %s', new_task)
                self.task.append(new_task)
                print(f"Updated tasks: {self.task}\n")
            elif operation == '2':
                old_task = input("Enter the name of the task to update: ")
                logger.info('User entered old task name for update: %s', old_task)
                if old_task in self.task:
                    new_task = input("Enter the new name of the task: ")
                    logger.info('User entered new task name for update: %s', new_task)
                    inx = self.task.index(old_task)
                    self.task[inx] = new_task
                    print(f"Updated tasks: {self.task}\n")
                else:
                    print("Task not found.\n")
            elif operation == '3':
                del_task = input("Enter the name of the task to delete: ")
                logger.info('User entered task name for deletion: %s', del_task)
                if del_task in self.task:
                    self.task.remove(del_task)
                    print(f"Updated tasks: {self.task}\n")
                else:
                    print("Task not found.\n")
            elif operation == '4':
                print("Exiting TODO list. Goodbye!")
                print(self.task)
                break
        

    #------------- decorator to confirm before executing the task -------------
    def task1(func):
        def wrapper(self, *args, **kwargs):
            x = input("Do you want to execute the task? (yes/no): ")
            if x == 'yes':
                res = func(self, *args, **kwargs)
                logger.info(f'Saving the files')
                return res
            else:
                print("Task execution cancelled.")
                logger.info(f'Task execution cancelled by user')
                return None
        return wrapper
    
    #------------- store the tasks in a file -----------------------------
    @task1
    def store(self):
        with open('task.txt', 'w') as f:
            f.write('\n'.join(self.task))
            logger.info(f'Tasks stored in tasts.txt')
            print(f"Tasks stored in tasts.txt - {self.task}")

        

if __name__ == "__main__":
    todo = TODO()
    todo.task_perform()
    todo.store()