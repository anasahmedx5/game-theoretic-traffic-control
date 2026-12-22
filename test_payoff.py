#from src.extensive_form import ExtensiveFormIntersectionGame

##game = ExtensiveFormIntersectionGame()
#game.display_tree()
from src.payoff import TrafficPayoffModel
from src.normal_form import NormalFormGame

model = TrafficPayoffModel()
actions, u1, u2 = model.get_2x2_matrices()

game = NormalFormGame(actions, actions, u1, u2)
game.display_matrix()