from django.urls import path
from .views import (
    note_list,
    edit_note,
    delete_note,
    note_list_api,
    note_detail_api
)

urlpatterns = [
    # HTML views
    path('', note_list, name='note_list'),
    path('edit/<int:id>/', edit_note, name='edit_note'),
    path('delete/<int:id>/', delete_note, name='delete_note'),

    # API endpoints
    path('api/notes/', note_list_api, name='note_list_api'),
    path('api/notes/<int:id>/', note_detail_api, name='note_detail_api'),
]
