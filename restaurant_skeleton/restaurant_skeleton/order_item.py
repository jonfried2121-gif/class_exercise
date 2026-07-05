# order_item.py - מחלקת פריט בהזמנה

from menu_item import MenuItem
from restaurant_skeleton.restaurant_skeleton.menu_item import Beverage, Appetizer


class OrderItem:
    """
    פריט בודד בהזמנה - מכיל MenuItem + כמות + הערות.
    
    שדות מופע:
        _menu_item (MenuItem): הפריט מהתפריט (פרטי)
        _quantity (int): כמות (פרטי)
        _notes (str): הערות מיוחדות (פרטי)
    """

    
    def __init__(self, menu_item: MenuItem, quantity: int = 1, notes: str = ""):
        """
        אתחול פריט בהזמנה.
        
        דרישות:
        - לשמור את menu_item ב-_menu_item
        - להשתמש ב-setter של quantity (לולידציה)
        - לשמור את notes ב-_notes
        
        Args:
            menu_item: הפריט מהתפריט
            quantity: כמות (ברירת מחדל: 1)
            notes: הערות (ברירת מחדל: מחרוזת ריקה)
        """
        self._menu_item = menu_item
        self._quantity = quantity
        self._notes = notes

    # --- Properties ---
    
    @property
    def menu_item(self) -> MenuItem:
        """מחזיר את הפריט מהתפריט"""
        return self._menu_item

    @property
    def quantity(self) -> int:
        """מחזיר את הכמות"""
        return self._quantity

    @quantity.setter
    def quantity(self, value: int):
        """
        קובע את הכמות.
        
        דרישות:
        - אם הכמות קטנה מ-1, להעלות ValueError עם הודעה "Quantity must be at least 1"
        """
        if value <= 0:
            raise ValueError("Quantity must be at least 1")
        self._quantity = value
    
    @property
    def notes(self) -> str:
        """מחזיר את ההערות"""
        return self._notes

    @notes.setter
    def notes(self, value: str):
        """קובע את ההערות"""
        self._notes = value

    @property
    def subtotal(self) -> float:
        """
        מחזיר סכום ביניים (מחיר × כמות).
        
        דרישות:
        - אם לפריט יש מתודת get_total_price (כמו Appetizer, Beverage), להשתמש בה
        - אחרת, להשתמש ב-price רגיל
        - להכפיל בכמות
        
        Returns:
            מחיר × כמות
        """
        if isinstance(self._menu_item,Appetizer):
            return Appetizer.get_total_price(self._menu_item) * self._quantity
        elif isinstance(self._menu_item,Beverage):
            return Beverage.get_total_price(self._menu_item) * self._quantity
        return self._menu_item.price * self._quantity




        raise NotImplementedError("Implement this method")
    
    # --- Magic Methods ---
    
    def __str__(self) -> str:
        """
        ייצוג מחרוזת.
        
        Returns:
            "quantity x name = $subtotal" או "quantity x name = $subtotal (notes)"
        """

        return f"{self._quantity} x {self._menu_item} = {OrderItem.subtotal}"

