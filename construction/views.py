from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.db import models  # Q объекти үчүн
from .models import Service, Order
from .forms import OrderForm, UserUpdateForm, ProfileUpdateForm, OrderEditForm  # OrderEditFormди импорттоо
from .models import Service, Order, Profile  # Profile моделин кошуңуз


def home(request):
    """Башкы бет - поиск жана фильтр менен"""
    services = Service.objects.all()

    # Поиск
    search_query = request.GET.get('search', '')
    if search_query:
        services = services.filter(
            models.Q(name__icontains=search_query) |
            models.Q(description__icontains=search_query)
        )

    # Категория боюнча фильтр
    category = request.GET.get('category', '')
    if category:
        services = services.filter(category=category)

    # Баа боюнча сорттоо
    sort = request.GET.get('sort', '')
    if sort == 'price_asc':
        services = services.order_by('price')
    elif sort == 'price_desc':
        services = services.order_by('-price')
    else:
        services = services.order_by('-created_at')

    # Акыркы 6 кызматты көрсөтүү (башкы бет үчүн)
    featured_services = services[:6]

    context = {
        'services': featured_services,
        'all_services': services,
        'search_query': search_query,
        'category': category,
        'sort': sort,
    }
    return render(request, 'construction/home.html', context)


def service_list(request):
    """Бардык кызматтар"""
    services = Service.objects.all()
    return render(request, 'construction/service_list.html', {'services': services})


def service_detail(request, service_id):
    """Кызмат жөнүндө толук маалымат"""
    service = get_object_or_404(Service, id=service_id)
    return render(request, 'construction/service_detail.html', {'service': service})


@login_required
def create_order(request, service_id):
    """Заказ берүү"""
    service = get_object_or_404(Service, id=service_id)

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.service = service
            order.save()
            messages.success(request, 'Заказыңыз ийгиликтүү кабыл алынды!')
            return redirect('construction:order_detail', order_id=order.id)
    else:
        form = OrderForm()

    return render(request, 'construction/create_order.html', {
        'form': form,
        'service': service
    })


@login_required
def order_detail(request, order_id):
    """Заказдын толук маалыматы"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'construction/order_detail.html', {'order': order})


@login_required
def my_orders(request):
    """Колдонуучунун бардык заказдары"""
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'construction/my_orders.html', {'orders': orders})


def register(request):
    """Катталуу view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Ийгиликтүү катталдыңыз!')
            return redirect('construction:home')
        else:
            messages.error(request, 'Катталууда ката кетти. Форманы туура толтуруңуз.')
    else:
        form = UserCreationForm()

    return render(request, 'users/register.html', {'form': form})


# ==================== ПРОФИЛЬ БӨЛҮМҮ ====================

@login_required
def profile_view(request):
    """Колдонуучунун профилин көрсөтүү"""
    # Эгерде профиль жок болсо, түзүү
    profile, created = Profile.objects.get_or_create(user=request.user)

    orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]

    context = {
        'profile': profile,
        'orders': orders,
        'orders_count': Order.objects.filter(user=request.user).count(),
    }
    return render(request, 'users/profile.html', context)


@login_required
def profile_edit(request):
    """Профилди оңдоо"""
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Профилиңиз ийгиликтүү жаңыртылды!')
            return redirect('construction:profile_view')
        else:
            messages.error(request, 'Ката кетти. Форманы туура толтуруңуз.')
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'users/profile_edit.html', context)


@login_required
def profile_delete_avatar(request):
    """Аватарды өчүрүү"""
    if request.method == 'POST':
        profile = request.user.profile
        if profile.avatar:
            profile.avatar.delete()
            profile.avatar = None
            profile.save()
            messages.success(request, 'Аватарыңыз ийгиликтүү өчүрүлдү!')
        else:
            messages.warning(request, 'Аватар жок!')
    return redirect('construction:profile_edit')


# ==================== ЗАКАЗДАРДЫ БАШКАРУУ ====================

@login_required
def order_cancel(request, order_id):
    """Заказды жокко чыгаруу"""
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # Жокко чыгарууга боло турган статустар
    if order.status in ['new', 'in_progress']:
        order.status = 'cancelled'
        order.save()
        messages.success(request, f'"{order.service.name}" заказы жокко чыгарылды!')
    else:
        messages.error(request, 'Бул заказды жокко чыгаруу мүмкүн эмес!')

    return redirect('construction:my_orders')


@login_required
def order_edit(request, order_id):
    """Заказды өзгөртүү (убакыт, дарек)"""
    order = get_object_or_404(Order, id=order_id, user=request.user)

    # Өзгөртүүгө боло турган статустар
    if order.status not in ['new']:
        messages.error(request, 'Бул заказды өзгөртүү мүмкүн эмес!')
        return redirect('construction:order_detail', order_id=order.id)

    if request.method == 'POST':
        form = OrderEditForm(request.POST, instance=order)
        if form.is_valid():
            form.save()
            messages.success(request, 'Заказыңыз ийгиликтүү өзгөртүлдү!')
            return redirect('construction:order_detail', order_id=order.id)
    else:
        form = OrderEditForm(instance=order)

    return render(request, 'construction/order_edit.html', {
        'form': form,
        'order': order
    })


@login_required
def order_repeat(request, order_id):
    """Заказды кайталоо (ошол эле кызмат менен жаңы заказ)"""
    old_order = get_object_or_404(Order, id=order_id, user=request.user)

    # Жаңы заказ түзүү
    new_order = Order.objects.create(
        user=request.user,
        service=old_order.service,
        address=old_order.address,
        phone=old_order.phone,
        date=timezone.now() + timezone.timedelta(days=1),
        comment=old_order.comment,
        status='new'
    )
    messages.success(request, f'"{old_order.service.name}" кызматына жаңы заказ түзүлдү!')
    return redirect('construction:order_detail', order_id=new_order.id)