from jchart import Chart
from jchart.config import DataSet


class ChartBaseHelper(Chart):
    chart_type = "pie"
    options = {
        "responsive": True,
        "maintainAspectRatio": False,
    }
    label_field = None
    title = None

    def get_datasets(self, **kwargs):
        colors = [
            "rgba(255, 99, 132, 0.6)",  # rojo
            "rgba(54, 162, 235, 0.6)",  # azul
            "rgba(255, 206, 86, 0.6)",  # amarillo
            "rgba(75, 192, 192, 0.6)",  # verde agua
            "rgba(153, 102, 255, 0.6)",  # violeta
            "rgba(255, 159, 64, 0.6)",  # naranja
        ]
        qs = self.get_queryset()
        return [
            DataSet(
                label=self.title,
                data=[m["total"] for m in qs],
                backgroundColor=colors[: len(qs)],
                borderColor="rgba(54, 162, 235, 1)",
                borderWidth=1,
            )
        ]

    def get_labels(self, **kwargs):
        qs = self.get_queryset()
        return [m[self.label_field] for m in qs]

    def get_queryset(self):
        """Sobrescribir en hijos si se requiere."""
        return None
