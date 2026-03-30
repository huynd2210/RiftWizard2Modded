from Level import *

from CommonContent import *

import random




def RandomImp():
	return random.choice([FireImp, SparkImp, IronImp])()


from .FireImp import FireImp
from .IronImp import IronImp
from .SparkImp import SparkImp
