from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from topup.serializers import TopUpOrderRequestSerializer
from django.contrib.admin.views.decorators import staff_member_required
from django.utils.decorators import method_decorator
from django.views.generic import TemplateView
from topup.models import TopUpOrder, TopUpProduct
from django.db.models import Count, Sum
from django.utils import timezone
from datetime import timedelta

class TopUpOrderCreateView(APIView):
    def post(self, request):
        serializer = TopUpOrderRequestSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Top-up order created successfully."}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@method_decorator(staff_member_required, name='dispatch')
class DashboardView(TemplateView):
    template_name = "dashboard.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        today = timezone.now()
        start_of_month = today.replace(day=1)
        last_7_days = today - timedelta(days=7)

        # 1. Top 5 Most Purchased Products
        top_products = TopUpProduct.objects.annotate(
            purchase_count=Count('topuporder')
        ).order_by('-purchase_count')[:5]

        # 2. Daily Revenue (Last 7 Days)
        daily_revenue = (
            TopUpOrder.objects.filter(status='success', created_at__gte=last_7_days)
            .extra({'day': "DATE(created_at)"})
            .values('day')
            .annotate(total=Sum('product__price'))
            .order_by('-day')
        )

        # 3. Failed Payment Count (Current Month)
        failed_count = TopUpOrder.objects.filter(
            status='failed',
            created_at__gte=start_of_month
        ).count()

        context.update({
            'top_products': top_products,
            'daily_revenue': daily_revenue,
            'failed_count': failed_count,
        })
        return context
