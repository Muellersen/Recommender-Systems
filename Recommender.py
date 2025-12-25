"""
Copyright 2022 Patrick Müller
Recommender-System
"""

from recommender_system import Recommender
from user_interface import *

state = 0
previous_state = 0
recommender = Recommender()
g = GUI(recommender, False)
g.init_all()

g.root.mainloop()