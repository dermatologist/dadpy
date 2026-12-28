import os.path

import pandas as pd


class DadLoad(object):
    """Loads the DAD sav files to pandas data frame

    Arguments:
        filepath {str} -- [path to the downloaded files]
        version {str} -- [Ex: dad201617c]
    """

    def __init__(self, filepath: str):

        self._filepath = filepath
        self.read_sample()

    def read_sample(self):
        if self._filepath.endswith(".sav"):
            self._dfs = pd.read_spss(self._filepath)
        else:
            self._dfs = pd.read_csv(self._filepath, dtype="str")
            self._dfs["ACT_LCAT"] = self._dfs["ACT_LCAT"].astype(float)
            self._dfs["TLOS_CAT"] = self._dfs["TLOS_CAT"].astype(float)
            self._dfs["ALC_LCAT"] = self._dfs["ALC_LCAT"].astype(float)
            self._dfs = self._dfs.fillna(" ")

    @property
    def sample(self):
        return self._dfs

    @property
    def full(self):
        return self._df

    @property
    def count(self):
        index = self._dfs.index
        return len(index)
