class VaccumEnvironment:
    def __init__(self):
        self.status={'A':'Dirty','B':'Dirty'}
        self.agent_location='A'
    def get_percept(self):
        return(self.agent_location,self.status[self.agent_location])
    def execute_action(self,action):
        if action=='suck':
            self.status[self.agent_location]='Clean'
        elif action=='move right':
            self.agent_location='B'
        elif action=='move left':
            self.agent_location='A'
class Simple:
    def select_action(self,percept):
        location,status=percept
        if status=='Dirty':
            return 'suck'
        elif location=='A':
            return 'move right'
        elif location=='B':
            return 'move left'
env=VaccumEnvironment()
agent=Simple()
for step in range(5):
    percept=env.get_percept()
    action=agent.select_action(percept)
    print("Percept:",percept,"Action:",action)
    env.execute_action(action)
