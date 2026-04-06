from env import SupportEnv

def run():
    print("[START]")

    env = SupportEnv()

    tasks = ["easy", "medium", "hard"]

    for task in tasks:
        print(f"[TASK] {task}")

        obs = env.reset(task)
        print(f"[STEP] Observation: {obs}")

        # Simple baseline agent (rule-based)
        ticket = obs["ticket"].lower()

        action = {}

        if "payment" in ticket or "charged" in ticket:
            action["category"] = "billing"
        elif "crash" in ticket or "not working" in ticket:
            action["category"] = "technical"
        else:
            action["category"] = "general"

        if task in ["medium", "hard"]:
            action["priority"] = "high"

        if task == "hard":
            action["action"] = "refund"

        result = env.step(action)

        print(f"[STEP] Action: {action}")
        print(f"[STEP] Reward: {result['reward']}")

    print("[END]")


if __name__ == "__main__":
    run()