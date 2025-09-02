class KnowledgeBase:
    def __init__(self):
        self.solution_patterns = []
        self.common_errors = []
        self.useful_theorems = []

    def add_pattern(self, pattern):
        self.solution_patterns.append(pattern)

    def add_error(self, error):
        self.common_errors.append(error)

    def add_theorem(self, theorem):
        self.useful_theorems.append(theorem)

    def get_patterns(self):
        return self.solution_patterns

    def get_errors(self):
        return self.common_errors

    def get_theorems(self):
        return self.useful_theorems

    def contribute(self, agent_name, contribution_type, content):
        if contribution_type == "pattern":
            self.add_pattern((agent_name, content))
        elif contribution_type == "error":
            self.add_error((agent_name, content))
        elif contribution_type == "theorem":
            self.add_theorem((agent_name, content))
