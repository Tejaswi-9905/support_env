import random

class SupportEnv:
    def __init__(self):
        self.tasks = {
            "easy": [
                {"text": "Payment failed but money deducted", "label": "billing"},
                {"text": "App crashes on login", "label": "technical"},
                {"text": "How to reset password?", "label": "general"}
            ],
            "medium": [
                {"text": "Refund not received", "label": "billing", "priority": "high"},
                {"text": "App slow performance", "label": "technical", "priority": "medium"}
            ],
            "hard": [
                {
                    "text": "Charged twice but refund not allowed as per policy",
                    "label": "billing",
                    "priority": "high",
                    "action": "deny"
                },
                {
                    "text": "App not working and user is very angry",
                    "label": "technical",
                    "priority": "high",
                    "action": "escalate"
                }
            ]
        }

        self.current = None
        self.level = None
        self.customer_mood = "normal"
        self.refund_allowed = True
        self.resolved = False

    def reset(self, level="easy"):
        self.level = level
        self.current = random.choice(self.tasks[level])

        text = self.current["text"].lower()

        
        self.customer_mood = "angry" if "angry" in text or "charged twice" in text else "normal"
        self.refund_allowed = False if "not allowed" in text or "policy" in text else True
        self.resolved = False

        return {
            "ticket": self.current["text"],
            "mood": self.customer_mood,
            "level": level
        }

    def step(self, action):
        reward = 0.0

        
        if action.get("category") == self.current["label"]:
            reward += 0.3
        else:
            reward -= 0.05   

        
        if self.level in ["medium", "hard"]:
            if action.get("priority") == self.current.get("priority"):
                reward += 0.2
            else:
                reward -= 0.05

            
            if action.get("category"):
                reward += 0.1

        
        if self.level == "hard":
            act = action.get("action")

            if act == "refund":
                if self.refund_allowed:
                    reward += 0.4
                    self.resolved = True
                else:
                    reward -= 0.2

            elif act == "escalate":
                reward += 0.3
                self.resolved = True

            elif act == "apologize":
                
                if self.customer_mood == "angry":
                    reward += 0.3   
                else:
                    reward += 0.1

            elif act == "deny":
                if not self.refund_allowed:
                    reward += 0.4
                    self.resolved = True
                else:
                    reward -= 0.1

            elif act == "ask_info":
                reward += 0.1

            else:
                reward -= 0.1

        
        reward = max(0.0, min(1.0, reward))

        done = True if self.level != "hard" else self.resolved

        return {
            "observation": {
                "ticket": self.current["text"],
                "mood": self.customer_mood
            },
            "reward": reward,
            "done": done,
            "info": self.current
        }

    def state(self):
        return {
            "ticket": self.current,
            "mood": self.customer_mood,
            "refund_allowed": self.refund_allowed
        }