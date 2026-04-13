import sys
import os
from environment import TaskEnv

# Configuration
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")

def run_inference(difficulty):
    env = TaskEnv(difficulty=difficulty)
    state = env.reset()
    
    # [START] Log
    print(f"[START] task={difficulty} env=task_env model={MODEL_NAME}")
    
    step_count = 0
    total_rewards = []
    
    while True:
        available_tasks = state['tasks']
        if not available_tasks:
            break
            
        step_count += 1
        
        # Simple Priority Agent Logic: Pick the task with the highest priority (lowest priority number)
        best_idx = 0
        min_priority = available_tasks[0]['priority']
        
        for i, t in enumerate(available_tasks):
            if t['priority'] < min_priority:
                min_priority = t['priority']
                best_idx = i
        
        action_name = available_tasks[best_idx]['name']
        state, reward, done, error = env.step(best_idx)
        
        total_rewards.append(reward)
        
        # [STEP] Log with strict formatting
        reward_str = f"{reward:.2f}"
        done_str = str(done).lower()
        error_str = "null" if error is None else error
        
        print(f"[STEP] step={step_count} action={action_name} reward={reward_str} done={done_str} error={error_str}")
        
        if done:
            break
            
    # [END] Log with strict formatting
    success = "true" if len(state['tasks']) == 0 else "false"
    score = sum(total_rewards) / env.initial_task_count
    rewards_str = ",".join([f"{r:.2f}" for r in total_rewards])
    
    print(f"[END] success={success} steps={step_count} score={score:.2f} rewards={rewards_str}")

if __name__ == "__main__":
    for level in ['easy', 'medium', 'hard']:
        run_inference(level)
