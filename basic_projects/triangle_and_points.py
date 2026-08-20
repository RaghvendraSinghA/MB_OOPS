import math


class Triangle():
    def __init__(self):
        self.points = []

    def add_point(self,x,y):
        self.points.append([x,y])

    def perimeter(self):

        if(len(self.points) != 3):

            if(len(self.points)>3):
                print("There are more than 3 points in triangle")
            else:
                print("There are less than 3 points in triangle")

            return -1
        else:
            a = self.points[0]
            b = self.points[1]
            c = self.points[2]

            ab = math.sqrt(pow((B[0]-A[0]),2) + pow((B[1]-A[1]),2))

            bc = math.sqrt(pow((C[0]-B[0]),2) + pow((C[1]-B[1]),2))

            ca = math.sqrt(pow((A[0]-C[0]),2) + pow((A[1]-C[1]),2))

            return ab+bc+ca


    def __eq__(self,other):


        if(len(self.points) != len(other.points)):
            print("Both are not equal")
            return -1

        visited = set()
        # visited is used for duplicates, what if
        # self---> [[0,0],[2,0],[0,0]]
        # other---> [[0,0],[2,0],[3,6]]

        #we are searching self triangle values in other, So 3,6 will be never
        # found and still without checking 3,6
        # output will be both are equal.

        for i in range(len(self.points)):
            x = self.points[i][0]
            y = self.points[i][1]

            found = False

            for j in range(len(other.points)):

                m = other.points[j][0]
                n = other.points[j][1]

                if(m==x and n==y and (j not in visited)):
                    visited.add(j)
                    found = True


            if(found == False):
                print("Both are not equal")
                return -1

        print("Both are equal")
        return 0





    def all_points(self):
         print(self.points)

    def remove_points_back(self):
        self.points.pop()



t1 = Triangle()
t1.add_point(0,0)
t1.add_point(0,3)
t1.add_point(4,0)


t2= Triangle()
t2.add_point(1,2)
t2.add_point(2,1)
t2.add_point(1,5)


t3 = Triangle()
t3.add_point(1,2)
t3.add_point(2,1)
t3.add_point(1,5)

print(t2==t3)

