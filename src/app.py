from sqlalchemy import create_engine,Column,Integer,String,Float
from sqlalchemy.orm import declarative_base,sessionmaker #class ro migire b table tabdil mikone

engine = create_engine('sqlite:///school.db',echo=False) #echo : dastorat sql ro to terminal minevise ==> True
engine.connect()

Base = declarative_base()

class User(Base):
    
    
    __tablename__ = 'student'
    
    id = Column(Integer,primary_key = True)
    name = Column(String)
    filed = Column(String)
    gpa = Column(Float)


Base.metadata.create_all(engine)

session = sessionmaker(bind=engine)
sessionlocal = session()


#insert user or something
'''
user1 = User(name = 'mmd',filed = 'Computer',gpa = 17.88)
user2 = User(name = 'arash',filed = 'doctor',gpa = 15.44)
#sessionlocal.add(user1)
#sessionlocal.add(user2)

sessionlocal.add_all([user1,user2])

sessionlocal.commit()
'''
#-----------------------------------------------------
#select user all

'''
user_lists = sessionlocal.query(User).all()
#print(user_lists)
for user in user_lists:
    print(user.name)
    print(user.filed)
    print(user.gpa)
    print('-'*20)
'''
#select user by id
'''
user_by_id = sessionlocal.query(User).filter_by(id = 2).first() #first baraye inke momkene bishtar 2 ta record peda kone
print(user_by_id.filed,user_by_id.name)
'''
#select user by name
'''
temp = sessionlocal.query(User).filter(User.name == 'mmd').all()
print(temp)
'''
#select user by name waye 2
'''
temp2 = sessionlocal.query(User).filter(User.name.like('%O%')).all()
print(temp2[0].name)
'''
#-----------------------------------------------------------------
#delete

'''
user = sessionlocal.query(User).filter_by(id = 1).first()
if user != None:
    
    sessionlocal.delete(user)
    sessionlocal.commit()
else:
    print('Your id not found')
'''

#------------------------------------------------------
#update

user = sessionlocal.query(User).filter_by(name = 'Omid').first()
user.gpa = 22
user.name = 'zzzzz'
user.filed = 'nnnn'
sessionlocal.commit()













