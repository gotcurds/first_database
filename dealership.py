from datetime import date, datetime
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship
from sqlalchemy import Date, String, ForeignKey, Float, Table, Column, Integer, create_engine

engine = create_engine("sqlite:///my_db.db")

Base = declarative_base()

service_mechanics = Table(
    "service_mechanics",
    Base.metadata,
    Column("service_tickets_id",Integer, ForeignKey("service_tickets.id")),
    Column("mechanics_id",Integer, ForeignKey("mechanics.id"))
)

class Customers(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(160),nullable=False)
    last_name: Mapped[str] = mapped_column(String(160),nullable=False)
    email: Mapped[str] = mapped_column(String(360), unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    service_ticket: Mapped[list['Service_Tickets']] = relationship('Service_Tickets', back_populates='customer')
    sales_invoice: Mapped[list['Sales_Invoice']] = relationship('Sales_Invoice', back_populates= 'customer' )

class Service_Tickets(Base):
    __tablename__ = "service_tickets"

    id: Mapped[int] = mapped_column(primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"),nullable=False)
    price: Mapped[int] = mapped_column(Integer, nullable=False)
    car_id: Mapped[int] = mapped_column(ForeignKey("car.id"),nullable=False)

    car: Mapped["Car"] = relationship("Car", back_populates="service_ticket")
    customer: Mapped["Customers"] = relationship("Customers", back_populates="service_ticket")
    mechanic: Mapped[list["Mechanics"]] = relationship("Mechanics", secondary=service_mechanics, back_populates="service_ticket")

class Mechanics(Base):
    __tablename__ = "mechanics"

    id: Mapped[int] = mapped_column(primary_key=True)
    role: Mapped[str] = mapped_column(String(160),nullable=False)
    employee_number: Mapped[int] = mapped_column(Integer, nullable=False)

    service_ticket: Mapped[list["Service_Tickets"]] = relationship("Service_Tickets",secondary=service_mechanics, back_populates="mechanic")

class Salesperson(Base):
    __tablename__ = "salesperson"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(160),nullable=False)
    last_name: Mapped[str] = mapped_column(String(160),nullable=False)

    sales_invoice: Mapped[list["Sales_Invoice"]] = relationship("Sales_Invoice", back_populates='salesperson')

class Sales_Invoice(Base):
    __tablename__ = "sales_invoice"

    id: Mapped[int] = mapped_column(primary_key=True)
    salesperson_id: Mapped[int] = mapped_column(ForeignKey("salesperson.id"),nullable=False)
    sale_date: Mapped[date] = mapped_column(Date,default=datetime.now())
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"),nullable=False)
    car_id: Mapped[int] = mapped_column(ForeignKey("car.id"),nullable=False)

    customer: Mapped["Customers"] = relationship("Customers", back_populates="sales_invoice")
    car: Mapped["Car"] = relationship("Car", back_populates="sales_invoice")
    salesperson: Mapped["Salesperson"] = relationship("Salesperson", back_populates='sales_invoice')

class Car(Base):
    __tablename__ = "car"

    id: Mapped[int] = mapped_column(primary_key=True)
    year: Mapped[int] = mapped_column(Integer,nullable=False)
    make: Mapped[str] = mapped_column(String(50),nullable=False)
    model: Mapped[str]  = mapped_column(String(50),nullable=False)
    price: Mapped[int] = mapped_column(Integer,nullable=False)

    sales_invoice: Mapped[list['Sales_Invoice']] = relationship('Sales_Invoice', back_populates= 'car')
    service_ticket: Mapped[list["Service_Tickets"]] = relationship("Service_Tickets",back_populates="car")


Base.metadata.create_all(engine)


