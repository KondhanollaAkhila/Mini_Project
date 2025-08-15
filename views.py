# Libraries
from django.shortcuts import render
from django.http import HttpResponse
import pandas as pd
import emoji
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
import itertools
from sklearn.naive_bayes import MultinomialNB
from sklearn import metrics
from sklearn.linear_model import PassiveAggressiveClassifier
import os

import seaborn as sns
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
# Input data files are available in the "../input/" directory.
# For example, running this (by clicking run or pressing Shift+Enter) will list the files in the input directory


#print(os.listdir("../input"))
df = pd.read_csv(r'C:\Users\AKHILA\Desktop\fake_job_post\fakenewsdetect\preprocessed_data.csv')



#replacing Body nan with Headline
'''for i in range(0,df.shape[0]-1):
	if(df.Body.isnull()[i]):
		df.Body[i] = df.Headline[i]'''
		
y = df.fraudulent
X = df.text

#train_test separation
X_train,X_test,y_train,y_test = train_test_split(X,y,test_size = 0.2)
#Ans_test=['Kenya parliament passes controversial election law amendment']
#0
'''
#Applying tfidf to the data set
tfidf_vect = TfidfVectorizer(stop_words = 'english')
tfidf_train = tfidf_vect.fit_transform(X_train)
tfidf_test = tfidf_vect.transform(X_test)
tfidf_test1= tfidf_vect.transform(Ans_test)
tfidf_df = pd.DataFrame(tfidf_train.A, columns=tfidf_vect.get_feature_names())'''



################ Home #################
def home(request):
	return render(request,'index.html')

######## SVM ######
def nvb(request):
	if request.method == 'POST':
		if request.method == 'POST':
			headline= request.POST.get('headline')
			print(headline)
			input=[headline]
			#;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
			#Ans_test=headline
			#Ans_test=['Kenya parliament passes controversial election law amendment']
			#Services announced for Solomon Caesar, gospel singer and brother of Pastor Shirley Caesar
			#Applying tfidf to the data set
			tfidf_vect = TfidfVectorizer(stop_words = 'english')
			tfidf_train = tfidf_vect.fit_transform(X_train)
			tfidf_test = tfidf_vect.transform(X_test)
			tfidf_test1= tfidf_vect.transform(input)
			tfidf_df = pd.DataFrame(tfidf_train.A, columns=tfidf_vect.get_feature_names())
			#Applying Naive Bayes
			clf = MultinomialNB() 
			clf.fit(tfidf_train, y_train)						# Fit Naive Bayes classifier according to X, y
			pred = clf.predict(tfidf_test)					   # Perform classification on an array of test vectors X.
			pred1 = clf.predict(tfidf_test1)					 # Perform classification on an array of test vectors X.
			print(pred)
			print(pred1)
			fakefalse=''
			if pred1==0:
				fakefalse='fake post'
			else:
				fakefalse='not a fake post'
			score = metrics.accuracy_score(y_test, pred)
			print("accuracy:   %0.3f" % score)
			cm = metrics.confusion_matrix(y_test, pred)
			print(cm)
			'''svc = SVC()
			svc.fit(tfidf_train, y_train)
			Y_pred = svc.predict(tfidf_test)
			acc_svc = round(svc.score(X_test, Y_test) * 100, 2)
			cm = confusion_matrix(Y_test, Y_pred)'''
			d = {'a': score, 'b': cm,'c':pred1,'e':fakefalse}
			return render(request,'NaiveBayes.html',d)
			
			#;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
		else:
			return HttpResponse('unsuccess')
def pac(request):	
	if request.method == 'POST':
		if request.method == 'POST':
			headline1= request.POST.get('headline1')
			print(headline1)
			input=[headline1]
			#;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
			#Ans_test=headline
			#Ans_test=['Kenya parliament passes controversial election law amendment']
			#Applying tfidf to the data set
			tfidf_vect = TfidfVectorizer(stop_words = 'english')
			tfidf_train = tfidf_vect.fit_transform(X_train)
			tfidf_test = tfidf_vect.transform(X_test)
			tfidf_test1= tfidf_vect.transform(input)
			tfidf_df = pd.DataFrame(tfidf_train.A, columns=tfidf_vect.get_feature_names())
			#Applying Passive Aggressive classifier
			linear_clf = PassiveAggressiveClassifier()
			linear_clf.fit(tfidf_train, y_train)
			pred = linear_clf.predict(tfidf_test)
			pred1 = linear_clf.predict(tfidf_test1)
			print(pred1)
			score = metrics.accuracy_score(y_test, pred)
			print("accuracy:   %0.3f" % score)
			cm = metrics.confusion_matrix(y_test, pred)
			print(cm)
			fakefalse=''
			if pred1==True:
				fakefalse='Fake Job Post'
			else:
				fakefalse='not a Fake Job Post'
			score = metrics.accuracy_score(y_test, pred)
			print("accuracy:   %0.3f" % score)
			cm = metrics.confusion_matrix(y_test, pred)
			print(cm)
			d = {'a': score, 'b': cm,'c':pred1,'e':fakefalse}
			return render(request,'NaiveBayes.html',d)
			
			#;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
		else:
			return HttpResponse('unsuccess')
def svm(request):	
	if request.method == 'POST':
		if request.method == 'POST':
			headline2= request.POST.get('headline1')
			print(headline2)
			input=[headline2]
			#;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
			#Ans_test=headline
			#Ans_test=['Kenya parliament passes controversial election law amendment']
			#Applying tfidf to the data set
			tfidf_vect = TfidfVectorizer(stop_words = 'english')
			tfidf_train = tfidf_vect.fit_transform(X_train)
			tfidf_test = tfidf_vect.transform(X_test)
			tfidf_test1= tfidf_vect.transform(input)
			tfidf_df = pd.DataFrame(tfidf_train.A, columns=tfidf_vect.get_feature_names())
			'''#Applying Passive Aggressive classifier
			linear_clf = PassiveAggressiveClassifier()
			linear_clf.fit(tfidf_train, y_train)
			pred = linear_clf.predict(tfidf_test)
			pred1 = linear_clf.predict(tfidf_test1)
			print(pred1)
			score = metrics.accuracy_score(y_test, pred)
			print("accuracy:   %0.3f" % score)
			cm = metrics.confusion_matrix(y_test, pred)
			print(cm)'''
			svc = SVC()
			svc.fit(tfidf_train, y_train)
			pred = svc.predict(tfidf_test)
			pred1 = svc.predict(tfidf_test1)
			print(pred1)
			#score = round(svc.score(y_test, pred) * 100, 2)
			#cm = confusion_matrix(Y_test, pred)
			fakefalse=''
			if pred1=='True':
				fakefalse='fakenews'
			else:
				fakefalse='not a fake news'
			score = metrics.accuracy_score(y_test, pred)
			print("accuracy:   %0.3f" % score)
			cm = metrics.confusion_matrix(y_test, pred)
			print(cm)
			d = {'a': 'score', 'b': 'cm','c':pred1,'e':fakefalse}
			return render(request,'NaiveBayes.html',d)
			
			#;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;
		else:
			return HttpResponse('unsuccess')		
def accuracy(request):
	df = pd.read_csv(r'C:\Users\AKHILA\Desktop\fake_job_post\fakenewsdetect\preprocessed_data.csv')
	#replacing Body nan with Headline
	'''for i in range(0,df.shape[0]-1):
		if(df.Body.isnull()[i]):
			df.Body[i] = df.Headline[i]'''
		
	y = df.fraudulent
	X = df.text

	#train_test separation
	X_train,X_test,y_train,y_test = train_test_split(X,y,test_size = 0.2)
	Ans_test=['Kenya parliament passes controversial election law amendment']
	#0

	#Applying tfidf to the data set
	tfidf_vect = TfidfVectorizer(stop_words = 'english')
	tfidf_train = tfidf_vect.fit_transform(X_train)
	tfidf_test = tfidf_vect.transform(X_test)
	tfidf_test1= tfidf_vect.transform(Ans_test)
	tfidf_df = pd.DataFrame(tfidf_train.A, columns=tfidf_vect.get_feature_names())

	#Applying Naive Bayes
	clf = MultinomialNB() 
	clf.fit(tfidf_train, y_train)						# Fit Naive Bayes classifier according to X, y
	pred = clf.predict(tfidf_test)					   # Perform classification on an array of test vectors X.
	pred1 = clf.predict(tfidf_test1)					 # Perform classification on an array of test vectors X.
	print(pred)
	print(pred1)
	score = metrics.accuracy_score(y_test, pred)
	print("accuracy:   %0.3f" % score)
	cm = metrics.confusion_matrix(y_test, pred)
	print(cm)
	#d = {'a': score, 'b': cm,'c':pred1}
	#Applying Passive Aggressive classifier
	linear_clf = PassiveAggressiveClassifier()
	linear_clf.fit(tfidf_train, y_train)
	pred2 = linear_clf.predict(tfidf_test)
	print(pred2)
	score2 = metrics.accuracy_score(y_test, pred2)
	print("accuracy:   %0.3f" % score2)
	cm2 = metrics.confusion_matrix(y_test, pred2)
	print(cm2)
	#svm algorithm starts here
	svc = SVC()
	svc.fit(tfidf_train, y_train)
	pred = svc.predict(tfidf_test)
	pred3 = svc.predict(tfidf_test)
	print(pred3)

	score3 = metrics.accuracy_score(y_test, pred3)
	print("accuracy:   %0.3f" % score3)
	cm3 = metrics.confusion_matrix(y_test, pred3)
	print(cm)
	
	#svm algorithm ends here
	e = {'f':score,'g':score2,'h':score3,}
	return render(request,'index.html',e)
			