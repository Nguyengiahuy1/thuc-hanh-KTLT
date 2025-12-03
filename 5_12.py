print("Sinh vien: Nguyen Gia Huy")
print("Ma so SV : 245752021610165")
print("##########################")
import numpy as np

# Du lieu dau vao
student_id = np.array([1023, 5202, 6230, 1671, 1682, 5241, 4532])
student_height = np.array([40., 42., 45., 41., 38., 40., 42.0])

# Su dung lexsort de sap xep theo nhieu cot
# uu tien sap xep theo height truoc, neu bang nhau thi theo id
indices = np.lexsort((student_id, student_height))

# In chi so sap xep
print("Chi so:")
print(indices)

# In du lieu da sap xep
print("Du lieu sap xep:")
for i in indices:
    print(student_id[i], student_height[i])
