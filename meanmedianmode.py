import numpy
from scipy import stats
list=[75,73,73,68,70,69,70,69,73,65,73,69]
mean=numpy.mean(list)
print("mean:",mean)
median=numpy.median(list)
print("median:",median)
mode=stats.mode(list)
print("mode:",mode.mode)
