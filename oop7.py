import random


class Playlist:
    def __init__(self,name, songs=None):
        self.name =name
        if songs==None:
            self.songs=[]
        else:
            self.songs=songs

    def __str__(self):
        arr= f"{self.name}\n"
        if self.songs is not None:
            for i in range(len(self.songs)):
                arr += f"{i},{self.songs[i]}\n"
            return arr

    def __repr__(self):
        t = (self.name,len(self.songs))
        return f"playlist {t}"

    def __getitem__(self, item):
        return self.songs[item]

    def __setitem__(self, key, value):
        if len(self.songs) >= key:
             self.songs[key] = value

    def __len__(self):
        return len(self.songs)

    def __eq__(self, other):
        equal = True
        for i in range(len(self.songs)):
            if self.songs[i] != other[i]:
                equal = False
                break
        return equal

    def __add__(self, other):
        return Playlist(self.songs + other.songs,self.name + other.name)

    def __contains__(self, item):
        return item in self.songs

    def __iter__(self):
        return iter(self.songs)

    def __bool__(self):
        if self.songs != None:
            return True
        return False

    def __iadd__(self, other:str|Playlist):
        if isinstance(other,str):
             self.songs.append(other)
        elif isinstance(other,Playlist):
             self.songs += other.songs
        return self

    def __delitem__(self, key):
        self.songs.pop(key)
        return self

    def add_song(self,song):
        self.songs.append(song)

    def remove_song(self,song):
        self.songs.remove(song)

    def shuffle(self):
        random.shuffle(self.songs)




a=Playlist("eng",["aa","ss","hh","kk"])
b=Playlist("ccc",["pp","kk","bb","zzz"])
a.shuffle()
print(a)
