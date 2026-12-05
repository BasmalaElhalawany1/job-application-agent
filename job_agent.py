import json
import os

STATUSES = ["applied", "interview", "offer", "rejected"]

class Application:
    def __init__(self, company, role, status="applied"):
        self.company = company
        self.role = role
        self.status = status

    def to_dict(self):
        return {"company": self.company, "role": self.role, "status": self.status}

    def __str__(self):
        return f"{self.company} | {self.role} | {self.status}"

class Tracker:
    def __init__(self, path="applications.json"):
        self.path = path
        self.applications = []
        self.load()

    def load(self):
        if os.path.exists(self.path):
            with open(self.path, encoding="utf-8") as f:
                self.applications = [Application(**d) for d in json.load(f)]

    def save(self):
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump([a.to_dict() for a in self.applications], f, indent=2)

    def add(self, company, role):
        app = Application(company, role)
        self.applications.append(app)
        self.save()
        return app

    def find(self, company):
        for a in self.applications:
            if a.company.lower() == company.lower():
                return a
        return None

    def set_status(self, company, status):
        app = self.find(company)
        if app is None or status not in STATUSES:
            return None
        app.status = status
        self.save()
        return app

    def count_by_status(self):
        counts = {s: 0 for s in STATUSES}
        for a in self.applications:
            counts[a.status] += 1
        return counts

class Tool:
    name = ""
    description = ""

    def __init__(self, tracker):
        self.tracker = tracker

    def run(self, **kwargs):
        raise NotImplementedError

class AddTool(Tool):
    name = "add"
    description = "add COMPANY as ROLE"

    def run(self, company, role):
        app = self.tracker.add(company, role)
        return f"Added: {app}"

class StatusTool(Tool):
    name = "set"
    description = "set COMPANY to STATUS"

    def run(self, company, status):
        app = self.tracker.set_status(company, status)
        if app is None:
            return "Company not found or status not valid"
        return f"Updated: {app}"

class ListTool(Tool):
    name = "list"
    description = "list"

    def run(self):
        if not self.tracker.applications:
            return "No applications yet"
        return "\n".join(str(a) for a in self.tracker.applications)

class SummaryTool(Tool):
    name = "summary"
    description = "summary"

    def run(self):
        return str(self.tracker.count_by_status())

TOOLS = [AddTool, StatusTool, ListTool, SummaryTool]

import re

class Agent:
    def __init__(self, tracker=None):
        self.tracker = tracker or Tracker()
        self.tools = {cls.name: cls(self.tracker) for cls in TOOLS}

    def decide(self, message):
        text = message.strip()
        m = re.match(r"add (.+?) as (.+)", text, re.IGNORECASE)
        if m:
            return "add", {"company": m.group(1).strip(), "role": m.group(2).strip()}
        m = re.match(r"set (.+?) to (\w+)", text, re.IGNORECASE)
        if m:
            return "set", {"company": m.group(1).strip(), "status": m.group(2).lower()}
        low = text.lower()
        if "summary" in low:
            return "summary", {}
        if "list" in low:
            return "list", {}
        return None, {}

    def handle(self, message):
        name, args = self.decide(message)
        if name is None:
            options = ", ".join(t.description for t in self.tools.values())
            return f"I did not understand. Try: {options}"
        return self.tools[name].run(**args)

def main():
    agent = Agent()
    print("Job Application Agent. Type 'quit' to exit.")
    while True:
        message = input("> ")
        if message.strip().lower() == "quit":
            break
        print(agent.handle(message))

if __name__ == "__main__":
    main()