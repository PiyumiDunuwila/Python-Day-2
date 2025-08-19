import matplotlib.pyplot as plt


fruits = ['Apple', 'Banana', 'Cherry', 'Date', 'Grape']
people = [30, 15, 25, 10, 20]


explode = (0.1, 0, 0, 0, 0)


plt.pie(
people,
labels=fruits,
autopct='%1.1f%%',
startangle=140,
explode=explode,
shadow=True
)


plt.title('Favorite Fruits Distribution')


plt.show()