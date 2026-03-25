import pandas as pd

class sentimodel:
    def __init__(self):  
        df = pd.read_csv('train.csv', encoding='ISO-8859-1')
        df = df.dropna(subset=['sentiment'])
        print(len(df))
        posmask = df["sentiment"] == "positive"
        neumask = df["sentiment"] == "neutral"
        negmask = df["sentiment"] == "negative"
        self.posdic ={}
        self.neudic ={}
        self.negdic ={}

        for i in df[posmask]["text"].values:
            for x in str(i).split(" "):
                if  x not in self.posdic: self.posdic[x] =0
                self.posdic[x] +=1

        for i in df[neumask]["text"].values:
            for x in str(i).split(" "):
                if  x not in self.neudic: self.neudic[x] =0
                self.neudic[x] +=1

        for i in df[negmask]["text"].values:
            for x in str(i).split(" "):
                if  x not in self.negdic: self.negdic[x] =0
                self.negdic[x] +=1

        suma = sum(self.posdic.values())
        sumb = sum(self.neudic.values())
        sumc = sum(self.negdic.values())
        for i in self.posdic.keys():
            self.posdic[i] = self.posdic[i]/suma

        for i in self.neudic.keys():
            self.neudic[i] = self.neudic[i]/sumb

        for i in self.negdic.keys():
            self.negdic[i] = self.negdic[i]/sumc
        
        total_masked = len(df[posmask | neumask | negmask])
        self.posP = len(df[posmask]) / len(df)
        self.neuP = len(df[neumask])/ len(df)
        self.negP = len(df[negmask])/ len(df)
        print(self.posP,self.neuP,self.negP)
        
    def get_pos(self,word):
        if word not in self.posdic:
            return (1/len(self.posdic))
        else:
            return self.posdic[word]
    def get_neu(self,word):
        if word not in self.neudic:
            return (1/len(self.neudic))
        else:
            return self.neudic[word]
    def get_neg(self,word):
        if word not in self.negdic:
            return (1/len(self.negdic))
        else:
            return self.negdic[word]