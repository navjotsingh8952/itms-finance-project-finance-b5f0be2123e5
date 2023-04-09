from datetime import datetime
from flask import Request
from sqlalchemy import Table, desc, nullslast
# from app import db
import sqlalchemy.orm


session: sqlalchemy.orm.Session = ""#db.session


def get_table_data(
    request: Request,
    model: Table,
    columns: list[str],
    search: list[str],
    start: int,
    length: int,
    draw: int,
):
    # process columns to form executable query
    selected_columns = [getattr(model.c, column) for column in columns]
    query = session.query(*selected_columns)
    total = query.count()

    order = get_table_sort(request, columns, model)

    # process fields to form executable query
    for field in search:
        column, value = field.split("=")
        if "_date" in column:
            start_date_str, end_date_str = value.split(",")
            start_date = datetime.strptime(start_date_str, "%d/%m/%Y").date()
            end_date = datetime.strptime(end_date_str, "%d/%m/%Y").date()
            query = query.filter(getattr(model.c, column).between(start_date, end_date))
        else:
            query = query.filter_by(**{column: value})
    total_filtered = query.count()

    # sorting, null last across all columns
    if order:
        query = query.order_by(*[nullslast(col) for col in order])
    else:
        query = query.order_by(nullslast(desc("creation_date")))

    # paginate
    query = query.offset(start).limit(length)

    # get data from db, format into dictionary
    data = [dict(row) for row in query.all()]

    return {
        "data": data,
        "draw": draw,
        "recordsFiltered": total_filtered,
        "recordsTotal": total,
    }


def get_table_sort(request: Request, columns: list[str], model: Table):
    order = []
    i = 0
    while True:
        col_index = request.form.get(f"order[{i}][column]")
        if col_index is None:
            break
        col_name = columns[int(col_index)]
        descending = request.form.get(f"order[{i}][dir]") == "desc"
        col = getattr(model.c, col_name)
        if descending:
            col = desc(col)
        order.append(col)
        i += 1
    return order


def get_column_name(model) -> list:
    column_name = []
    column_descriptions = session.query(model).column_descriptions
    for meta in column_descriptions:
        column_name.append(meta["name"])
    return column_name
