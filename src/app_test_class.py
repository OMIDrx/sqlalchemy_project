from sqlalchemy import create_engine,Column,Integer,String,Float
from sqlalchemy.orm import declarative_base,sessionmaker #class ro migire b table tabdil mikone

engine = create_engine('sqlite:///Teacher.db',echo=False) #echo : dastorat sql ro to terminal minevise ==> True
engine.connect()

Base = declarative_base()

class User(Base):
    
    
    __tablename__ = 'Teacher'
    
    id = Column(Integer,primary_key = True)
    full_name = Column(String)
    personal_id = Column(Integer)
    salary = Column(Float)


Base.metadata.create_all(engine)

session = sessionmaker(bind=engine)
sessionlocal = session()


#insert user or something

user1 = User(full_name = 'mmd',personal_id = '44',salary = 17.88)
user2 = User(full_name = 'omid',personal_id = '22',salary = 17.88)

sessionlocal.add_all([user1,user2])

sessionlocal.commit()
'''
#-----------------------------------------------------
#select user all


user_lists = sessionlocal.query(User).all()
for user in user_lists:
    print(user.full_name)
    print(user.personal_id)
    print(user.salary)
    print('-'*20)

#select user by id

user_by_id = sessionlocal.query(User).filter_by(id = 2).first() #first baraye inke momkene bishtar 2 ta record peda kone
print(user_by_id.personal_id,user_by_id.full_name)

#select user by name

temp = sessionlocal.query(User).filter(User.full_name == 'mmd').all()
print(temp)

#select user by name waye 2

temp2 = sessionlocal.query(User).filter(User.full_name.like('%O%')).all()
print(temp2[0].name)

#---------------------------------------------------------
#delete


user = sessionlocal.query(User).filter_by(id = 1).first()
if user != None:
    
    sessionlocal.delete(user)
    sessionlocal.commit()
else:
    print('Your id not found')


#------------------------------------------------------
#update

user = sessionlocal.query(User).filter_by(full_name = 'Omid').first()
user.salary = 22
user.full_name = 'zzzzz'
user.personal_id = 'nnnn'
sessionlocal.commit()
'''