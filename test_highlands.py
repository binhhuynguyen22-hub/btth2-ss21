import pytest
import pos_logic

def test_calculate_total():
    pos_logic.current_order.clear()
    pos_logic.current_order.append({"code": "P1", "name": "Phin Sữa Đá", "price": 35000, "quantity": 2})
    pos_logic.current_order.append({"code": "F1", "name": "Freeze Trà Xanh", "price": 55000, "quantity": 1})
    
    result = pos_logic.calculate_total()
    assert result == 125000

def test_invalid_quantity():
    pos_logic.current_order.clear()
    with pytest.raises(Exception) as exc_info:
        pos_logic.add_to_order("P1", "-5")
    assert getattr(exc_info.value, "type", None) == "InvalidQuantityError"