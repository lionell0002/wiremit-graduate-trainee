from fastapi import FastAPI, HTTPException
from app.database import get_connection
from pydantic import BaseModel, Field
from decimal import Decimal
from app.fee import calculate_fee

class TransferCreate(BaseModel): #creates a class called TransferCreate
    customer_id: int = Field(alias="customerId")
    recipient_id: int = Field(alias="recipientId")
    amount: Decimal

app = FastAPI()

@app.get("/health")
def health_check():
    try:
        connection = get_connection() #our function connects to postgres
        connection.close() #our function closes when a connection is established

        return {"status":"ok"}
    except Exception:
        # raises an expection when theres an error when database unavailable
        raise HTTPException(
            status_code=503, 
            detail="Database connection failed"
        ) 


@app.post("/transfers", status_code=201)
def create_transfer(transfer: TransferCreate):

    connection = get_connection()
    cursor = connection.cursor() #enables Python to execute SQL queries and return results

    try:
        # Check if customer exists
        cursor.execute(
            "select id from customers where id = %s",
            (transfer.customer_id,)
        )

        customer = cursor.fetchone()

        if customer is None:
            raise HTTPException(
                status_code=400,
                detail="Customer does not exist"
            )

        # Check whether recipient belongs to customer
        cursor.execute(
            """select id from recipients
               where id = %s and customer_id = %s""",
            (transfer.recipient_id, transfer.customer_id)
        )

        recipient = cursor.fetchone()

        if recipient is None:
            raise HTTPException(
                status_code=400,
                detail="Recipient does not belong to this customer"
            )

        # Check amount range
        if transfer.amount < 10 or transfer.amount > 1000:
            raise HTTPException(
                status_code=400,
                detail="Transfer amount must be between 10 and 1000"
            )

        # Calculate fee and total
        fee = calculate_fee(transfer.amount)
        total = transfer.amount + fee

        # Insert transfer into database
        cursor.execute(
            """
            insert into transfers
            (customer_id, recipient_id, amount, fee, total, status)
            values (%s, %s, %s, %s, %s, %s)
            returning id, customer_id, recipient_id, amount, fee, total, status, created_at
            """,
            (
                transfer.customer_id,
                transfer.recipient_id,
                transfer.amount,
                fee,
                total,
                "PENDING"
            )
        )

        new_transfer = cursor.fetchone()

        connection.commit()

        return {
            "id": new_transfer[0],
            "customerId": new_transfer[1],
            "recipientId": new_transfer[2],
            "amount": str(new_transfer[3]),
            "fee": str(new_transfer[4]),
            "total": str(new_transfer[5]),
            "status": new_transfer[6],
            "createdAt": new_transfer[7]
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

@app.get("/transfers/{transfer_id}")
def get_transfer(transfer_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            select id, customer_id, recipient_id, amount, fee, total, status, created_at
            from transfers
            where id = %s
            """, (transfer_id,)
        )

        transfer = cursor.fetchone()

        if transfer is None:
            raise HTTPException(
                status_code=404,
                detail="Transfer not found"
            )
        return {
            "id": transfer[0],
            "customerId": transfer[1],
            "recipientId": transfer[2],
            "amount": str(transfer[3]),
            "fee": str(transfer[4]),
            "total": str(transfer[5]),
            "status": transfer[6],
            "createdAt": transfer[7]
        }

    except Exception:
        raise

    finally:
        cursor.close()
        connection.close()

@app.patch("/transfers/{transfer_id}/cancel")
def cancel_transfer(transfer_id: int):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            select status 
            from transfers
            where id = %s
            """, (transfer_id,)
        )

        transfer = cursor.fetchone()

        if transfer is None:
            raise HTTPException(
                status_code=404,
                detail="transfer not found"
            )

        if transfer[0] != "PENDING":
            raise HTTPException(
                status_code=409,
                detail="Only pending transfers can be cancelled"
            )

        cursor.execute(
            """
            update transfers
            set status = 'CANCELLED'
            where id = %s
            returning id, customer_id, recipient_id, amount, fee, total, status, created_at
            """, (transfer_id,)
        )

        cancelled_transfer = cursor.fetchone()

        connection.commit()

        return {
            "id": cancelled_transfer[0],
            "customerId": cancelled_transfer[1],
            "recipientId": cancelled_transfer[2],
            "amount": str(cancelled_transfer[3]),
            "fee": str(cancelled_transfer[4]),
            "total": str(cancelled_transfer[5]),
            "status": cancelled_transfer[6],
            "createdAt": cancelled_transfer[7]
        }

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()

@app.get("/customers/{customer_id}/transfers")
def get_customer_transfers(customer_id: int, status: str = None):

    connection = get_connection()
    cursor = connection.cursor()

    try:
        #check whether customer exists
        cursor.execute(
            "select id from customers where id = %s", (customer_id,)
        )

        customer = cursor.fetchone()

        if customer is None:
            raise HTTPException(
                status_code=404,
                detail="customer not found"
            )

        #retrieve customer transfers
        if status:
            cursor.execute(
                """
                select id, customer_id, recipient_id, amount, fee, total, status, created_at
                from transfers
                where customer_id = %s and status = %s
                order by created_at DESC
                """, (customer_id, status.upper())
            )
        else:
            cursor.execute(
                """ 
                select id, customer_id, recipient_id, amount, fee, total, status, created_at
                from transfers
                where customer_id = %s
                order by created_at DESC
                """, (customer_id,)
            )

        transfers = cursor.fetchall()

        return [
            {
                "id": transfer[0],
                "customerId": transfer[1],
                "recipientId": transfer[2],
                "amount": str(transfer[3]),
                "fee": str(transfer[4]),
                "total": str(transfer[5]),
                "status": transfer[6],
                "createdAt": transfer[7]
            }
            for transfer in transfers
        ]

    finally:
        cursor.close()
        connection.close()