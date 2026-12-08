from django.urls import path
from . import views

urlpatterns = [
    path("", views.catalogue, name="catalogue"),
    path("werkzeuge/<int:tool_id>/reservieren/", views.reserve, name="reserve"),
    path("meine-reservationen/", views.my_reservations, name="my_reservations"),
    path("reservationen/<int:reservation_id>/stornieren/", views.cancel, name="cancel"),
    path("freiwillige/", views.volunteer_dashboard, name="volunteer_dashboard"),
    path("freiwillige/<int:reservation_id>/ausgeben/", views.issue, name="issue"),
    path("freiwillige/<int:reservation_id>/zuruecknehmen/", views.return_tool, name="return_tool"),
    path("freiwillige/mitglieder/<int:user_id>/einfuehrung/", views.edit_training, name="edit_training"),
    path("freiwillige/werkzeuge/<int:tool_id>/zustand/", views.edit_tool_condition, name="edit_tool_condition"),
]
