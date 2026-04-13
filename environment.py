class TaskEnv:
    def __init__(self, difficulty='easy'):
        self.difficulty = difficulty
        self.tasks = self._get_tasks(difficulty)
        self.completed_tasks = []
        self.total_reward = 0.0
        self.initial_task_count = len(self.tasks)

    def _get_tasks(self, difficulty):
        if difficulty == 'easy':
            return [
                {"name": "Data_Backup", "priority": 3},
                {"name": "Security_Patch", "priority": 1}
            ]
        elif difficulty == 'medium':
            return [
                {"name": "Email_Server_Update", "priority": 2},
                {"name": "Firewall_Audit", "priority": 1},
                {"name": "User_Account_Cleanup", "priority": 3}
            ]
        elif difficulty == 'hard':
            return [
                {"name": "Database_Migration", "priority": 1},
                {"name": "Network_Overhaul", "priority": 1},
                {"name": "Software_Licensing", "priority": 3},
                {"name": "Cloud_Optimization", "priority": 2},
                {"name": "API_Rate_Limiting", "priority": 2},
                {"name": "Legacy_Code_Review", "priority": 3}
            ]
        return []

    def reset(self):
        self.tasks = self._get_tasks(self.difficulty)
        self.completed_tasks = []
        self.total_reward = 0.0
        self.initial_task_count = len(self.tasks)
        return self.state()

    def state(self):
        return {
            "tasks": self.tasks.copy(),
            "completed": self.completed_tasks.copy(),
            "total_reward": self.total_reward
        }

    def step(self, action_idx):
        if not (0 <= action_idx < len(self.tasks)):
            return self.state(), 0.0, len(self.tasks) == 0, "Invalid task index"
        
        task = self.tasks.pop(action_idx)
        reward = 0.0
        if task['priority'] == 1:
            reward = 1.0
        elif task['priority'] == 2:
            reward = 0.6
        elif task['priority'] == 3:
            reward = 0.3
        
        self.completed_tasks.append(task)
        self.total_reward += reward
        done = (len(self.tasks) == 0)
        
        return self.state(), reward, done, None

    def close(self):
        pass
