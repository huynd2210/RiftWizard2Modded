from Level import *

from CommonContent import *

import random




def SparkImpGiant():
	unit = SparkImp()
	unit.name = "Giant Spark Imp"
	unit.asset_name = "spark_imp_giant"
	unit.max_hp = 33
	unit.spells[0].damage = 9
	unit.spells[0].range = 4
	return unit


from .SparkImp import SparkImp
