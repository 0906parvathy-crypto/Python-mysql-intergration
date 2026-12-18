from idlelib import query
from unittest import result

import mysql.connector
from mysql.connector import cursor


class BookManagement:
    def __init__(self):
        try:

            self.con=mysql.connector.connect(user='root',
                                            host='localhost',
                                            password='parvathy')
            self.cursor=self.con.cursor()
            self.cursor.execute('CREATE DATABASE IF NOT EXISTS Bookstore')
            self.cursor.execute('Use bookstore')
            query='''create table books(book_id int primary key,title varchar(50),author varchar(20),category varchar(20),price int,stock int)'''
            self.cursor.execute(query)
            print('Database and table created successfully')
        except mysql.connector.Error as e:
            print('Database Error:',e)

    def create(self):
        try:
            book_id=int(input('Enter Book Id:'))
            title=input('Enter Book title:')
            author=input('Enter Author:')
            category=input('Enter category:')
            price=int(input('Enter price:'))
            stock=int(input('Enter stock:'))
            query='insert into books(book_id,title,author,category,price,stock)values(%s,%s,%s,%s,%s,%s)'
            data=(book_id,title,author,category,price,stock)
            cursor=self.con.cursor()
            cursor.execute(query,data)
            self.con.commit()
            print('Book Inserted Successfully')
        except Exception as e:
            print('Insertion failed',e)

    def display_books(self):
        try:
            cursor=self.con.cursor()
            query='select * from books'
            cursor.execute(query)
            result=cursor.fetchall()
            if result:
                for i in result:
                    print(i)
            else:
                print('No Books Available')
        except Exception as e:
            print('Display Book Details Failed',e)

    def search(self):
        try:
            book_id=int(input('Enter Book Id to search'))
            cursor=self.con.cursor()
            query='select * from books where book_id=%s'
            data=(book_id,)
            cursor.execute(query,data)
            result=cursor.fetchone()
            if result:
                print('Book Details:',result)
            else:
                print('Book Not Found')
        except Exception as e:
            print('Error',e)

    def update(self):
        try:
            book_id=int(input('Enter Book Id'))
            price=int(input('Enter New Price'))
            cursor=self.con.cursor()
            query='update books set price=%s where book_id=%s'
            data=(price,book_id)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print('Price Updated Successfully')
                print('Records Updated',cursor.rowcount)
            else:
                print('Book not found')
        except Exception as e:
            print('Error:',e)

    def delete(self):
        try:
            book_id=int(input('Enter Book Id to delete'))
            cursor=self.con.cursor()
            query='delete from books where book_id=%s'
            data=(book_id,)
            cursor.execute(query,data)
            self.con.commit()
            if cursor.rowcount>0:
                print('Book Deleted Successfully')
            else:
                print('Book Not found')
        except Exception as e:
            print('Error:',e)

    def display(self):
        try:
            cursor=self.con.cursor()
            query='select * from books where price <500'
            cursor.execute(query)
            result=cursor.fetchall()
            if result:
                for i in result:
                    print(i)
            else:
                print('No Books Found Below 500')
        except Exception as e:
            print('Error:',e)

    def count(self):
        try:
            cursor=self.con.cursor()
            query='select category,count(*) from books group by category'
            cursor.execute(query)
            result=cursor.fetchall()

        except Exception as e:
            print('Error',e)

    def menu(self):
        while True:
            print("\n1.Insert Book")
            print("2.Display Books")
            print("3.Search Book")
            print("4.Update Price")
            print("5.Delete Book")
            print("6.Books Below 500")
            print("7.Count Books by Category")
            print("8.Second Highest Price")
            print("9.Exit")

            try:
                choice=int(input("Enter your choice:"))

                if choice==1:
                    self.create()
                elif choice==2:
                    self.display_books()
                elif choice==3:
                    self.search()
                elif choice==4:
                    self.update()
                elif choice==5:
                    self.delete()
                elif choice==6:
                    self.books_display()
                elif choice==7:
                    self.count_category()
                elif choice==8:
                    self.second_highest_price()
                elif choice==9:
                    print("Exit")
                    self.con.close()
                    break
                else:
                    print("Invalid choice")

            except ValueError:
                print("Enter a valid number")

b=BookManagement()
b.menu()


