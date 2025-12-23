import matplotlib.pyplot as plt
import random
x = [i for i in range(0, 200)]
y = [random.randint(0, 100) for i in range(0, 200)]
plt.figure(figsize=(100, 20))
plt.xlabel("ДОЗА, мг")
plt.ylabel("ОСТАВШЕЕСЯ ВРЕМЯ ПАЦИЕНТА, с")
plt.grid(True)
plt.title("ОРЭШКЕ БЕХБОБ")
plt.bar(x, y, label='КАКУЛЯ', color="green")
plt.plot(x, y, marker="o", markersize=6, color='r')
plt.legend(loc='best')
plt.show()