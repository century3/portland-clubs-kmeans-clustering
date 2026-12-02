import os
import matplotlib.pyplot as plt
import numpy as np
import kMeans

# NumPy 2.x 移除了 mat，kMeans.py 依赖它，这里用 asmatrix 兼容
kMeans.mat = np.asmatrix

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# clusterClubs 内部只调用 plt.show()，这里在显示前先把图保存下来
_show = plt.show
def _saveAndShow(*args, **kwargs):
    plt.savefig('clusterClubs_k5.png', dpi=120)
    _show(*args, **kwargs)
plt.show = _saveAndShow

kMeans.clusterClubs(numClust=5)
