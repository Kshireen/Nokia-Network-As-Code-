from django.contrib.auth.models import BaseUserManager




class CustomUserManager(BaseUserManager):


    def create(self, email, first_name, last_name, username, password, phone_number=None, confirm_password=None):
         
         if not email:
              raise ValueError('Email is required')
         
         if len(password)<4:
              raise ValueError('Password must contains at east 4 characters')
        
        
        
         user = self.model(

                    first_name   =  first_name,
                    last_name    =  last_name,
                    username     =  username,
                    phone_number =  phone_number,
                    email        =  self.normalize_email(email=email),

         )
         user.set_password(password)
         user.save(using=self._db)
         return user
    


    def create_user(self, email,first_name, username, last_name, terms_condition, password, confirm_password=None , phone_number=None):
         
         
         if not email:
              raise ValueError('Email is required')
         
         user = self.model(
              
                    email           = self.normalize_email(email=email),
                    first_name      = first_name,
                    last_name       = last_name,
                    username        = username,
                    phone_number    = phone_number,
                    terms_condition = terms_condition,
                           
                    )
         
         user.set_password(password)
         user.save(using= self._db)
         return user
    


    def create_superuser(self,email,username, first_name, last_name, terms_conditions, password, confirm_password=None, phone_number=None):
         
         user = self.create_user(
              
              email             = email,
              password          = password,
              username          = username,
              confirm_password  = confirm_password,
              phone_number      = phone_number,
              first_name        = first_name,
              last_name         = last_name,
              terms_condition   = terms_conditions

            )
         
         user.is_admin      = True
         user.is_verified   = True
         user.save(using= self._db)

         return user
