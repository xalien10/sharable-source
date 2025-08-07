from typing import Any

from formbuilder.bases import FormActionBase


class RatingAction(FormActionBase):

    async def execute(self, data):
        return self._calculate_employee_rating(data)

    def _calculate_employee_rating(self, data: dict[str, Any]) -> Any:
        if data.get("designation"):
            data.update({"rating": len(data.get("designation"))})
        return data
