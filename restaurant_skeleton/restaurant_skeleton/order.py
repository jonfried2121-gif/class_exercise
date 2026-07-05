# order.py - מחלקת הזמנה

from datetime import datetime
from menu_item import MenuItem
from order_item import OrderItem
from table import Table


class Order:
    """
    הזמנה שלמה של שולחן.
    
    שדות מחלקה:
        _order_counter (int): מונה הזמנות - עולה ב-1 בכל יצירה (פרטי)
        DEFAULT_TIP_PERCENT (float): אחוז טיפ ברירת מחדל (10.0)
    
    שדות מופע:
        _order_id (int): מזהה ייחודי (נקבע אוטומטית מהמונה)
        _table (Table): אובייקט השולחן
        _items (list): רשימת OrderItem
        _created_at (datetime): זמן פתיחת ההזמנה
        _is_closed (bool): האם ההזמנה נסגרה
    """
    
    _order_counter: int = 0
    DEFAULT_TIP_PERCENT: float = 10.0
    
    def __init__(self, table: Table):
        """
        אתחול הזמנה.
        
        דרישות:
        - להעלות את _order_counter ב-1
        - לשמור את הערך החדש של המונה ב-_order_id
        - לשמור את table ב-_table
        - לאתחל _items לרשימה ריקה
        - לשמור את הזמן הנוכחי ב-_created_at (datetime.now())
        - לאתחל _is_closed ל-False
        
        Args:
            table: אובייקט השולחן
        """
        Order._order_counter += 1
        self._order_id =  Order._order_counter
        self._table =table
        self._items =[]
        self._created_at = (datetime.now())
        self._is_closed= False

    # --- Properties ---
    
    @property
    def order_id(self) -> int:
        """מחזיר את מזהה ההזמנה"""
        return self._order_id

    @property
    def table(self) -> Table:
        """מחזיר את אובייקט השולחן"""
        return self._table

    @property
    def items(self) -> list:
        """
        מחזיר עותק של רשימת הפריטים.
        
        דרישות:
        - להחזיר עותק (copy) ולא את הרשימה עצמה
        """
        copy = self._items
        return copy

    @property
    def is_closed(self) -> bool:
        """מחזיר האם ההזמנה נסגרה"""
        if self._is_closed == True:
            return True
        return False

    @property
    def created_at(self) -> datetime:
        """מחזיר את זמן יצירת ההזמנה"""
        return self._created_at

    # --- Methods ---
    
    def add_item(self, menu_item: MenuItem, quantity: int = 1, notes: str = "") -> OrderItem:
        """
        הוספת פריט להזמנה.
        
        דרישות:
        - אם ההזמנה סגורה, להעלות Exception עם הודעה "Cannot add items to closed order"
        - לבדוק אם הפריט כבר קיים (לפי שם ואותן הערות)
          - אם כן: להוסיף לכמות הקיימת
          - אם לא: ליצור OrderItem חדש ולהוסיף לרשימה
        - להחזיר את ה-OrderItem
        
        Args:
            menu_item: הפריט מהתפריט
            quantity: כמות
            notes: הערות
            
        Returns:
            ה-OrderItem שנוסף/עודכן
        """
        if self.is_closed == True:
            raise Exception("Cannot add items to closed order")
        flagg = False

        for i in range(len(self._items)):
            if menu_item.name == self._items[i].menu_item.name and menu_item.description == self._items[i].menu_item.description:
                self._items[i].quantity += quantity
                return self._items[i]
        if not flagg:
            self._items.append(OrderItem(menu_item,quantity,notes))
        return self._items[len(self._items)-1]





    
    def remove_item(self, menu_item: MenuItem) -> bool:
        """
        הסרת פריט מההזמנה.
        
        דרישות:
        - אם ההזמנה סגורה, להעלות Exception עם הודעה "Cannot remove items from closed order"
        - לחפש פריט עם אותו menu_item ולהסיר אותו
        
        Returns:
            True אם נמצא והוסר, False אחרת
        """
        if self._is_closed:
            raise Exception("Cannot remove items from closed order")
        for i in range(len(self._items)):
            if menu_item.name == self._items[i].menu_item.name:
                self._items.pop(i)
                return True
        return False

    
    def get_subtotal(self) -> float:
        """
        מחזיר סכום ביניים (לפני טיפ).
        
        Returns:
            סכום כל ה-subtotal של הפריטים
        """
        summ = 0
        for order in self._items:
            summ += order.subtotal
        return summ

    def get_total(self, tip_percent: float = None) -> float:
        """
        מחזיר סכום כולל עם טיפ.
        
        דרישות:
        - אם tip_percent הוא None, להשתמש ב-DEFAULT_TIP_PERCENT
        - לחשב: subtotal + (subtotal × tip_percent / 100)
        
        Args:
            tip_percent: אחוז טיפ (ברירת מחדל: None)
            
        Returns:
            סכום כולל טיפ
        """
        if tip_percent is not None:
            return (self.get_subtotal() * tip_percent /100) + self.get_subtotal()
        return (self.get_subtotal() * Order.DEFAULT_TIP_PERCENT /100) + self.get_subtotal()

    def get_bill(self, tip_percent: float = None) -> str:

        if tip_percent is not None:

        
            return f''' bill
            ========================================
            Bill - {self._order_id}
            Table: {self._table}
            Time: {self._created_at}
            ========================================
            (items list)
            {self._items}
            ----------------------------------------
            Subtotal: ${self.get_subtotal()}
            Tip (X%): ${tip_percent}
            ========================================
            Total: ${self.get_total(tip_percent)}
            ========================================'''
        return f''' bill
                   ========================================
                   Bill - {self._order_id}
                   Table: {self._table}
                   Time: {self._created_at}
                   ========================================
                   (items list)
                   {self._items}
                   ----------------------------------------
                   Subtotal: ${self.get_subtotal()}
                   Tip (X%): ${Order.DEFAULT_TIP_PERCENT}
                   ========================================
                   Total: ${self.get_total()}
                   ========================================'''


    def close(self):
        self._is_closed = True
        self.table.free()


    
    # --- Class Methods ---
    
    @classmethod
    def get_total_orders(cls) -> int:
        """מחזיר כמה הזמנות נוצרו בסה"כ"""
        return cls._order_counter
    # --- Magic Methods ---
    
    def __len__(self) -> int:
        """מחזיר כמות פריטים בהזמנה"""
        return len(self._items)
    def __str__(self) -> str:
        """
        ייצוג מחרוזת.
        
        Returns:
            "Order #X (Table Y) - Z items - Open/Closed"
        """
        if self._is_closed:
            return f"{self._order_id} (table{self._table}) - {len(self._items)} - closed "
        return f"{self._order_id} (table{self._table}) - {len(self._items)} - open "
