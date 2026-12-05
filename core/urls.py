"""
URL configuration for core project - Industry Level API Documentation
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

admin.site.site_header = 'SkillConnect Admin Panel'
admin.site.site_title = 'SkillConnect Admin'
admin.site.index_title = 'Welcome to SkillConnect Administration'

try:
    from rest_framework import permissions
    from drf_yasg.views import get_schema_view
    from drf_yasg import openapi
    SWAGGER_AVAILABLE = True
except ImportError:
    SWAGGER_AVAILABLE = False

if SWAGGER_AVAILABLE:
    schema_view = get_schema_view(
        openapi.Info(
            title="SkillConnect API",
            default_version='v1',
            description="""
            🚀 **Professional Career Platform API**
            
            Complete REST API for SkillConnect - India's comprehensive career development platform.
            
            - 🔐 JWT Authentication System
            - 👤 User Profile Management  
            - 💼 Job Search & Applications
            - 🛠️ 13 Career Development Tools
            - 📱 Mobile-First Design
            
            Use JWT Bearer tokens: `Authorization: Bearer <your-token>`
            
            - Authenticated users: 1000 requests/hour
            - Anonymous users: 100 requests/hour
            """,
            terms_of_service="https://skillconnect.com/terms/",
            contact=openapi.Contact(
                email="api@skillconnect.com",
                url="https://skillconnect.com/contact/"
            ),
            license=openapi.License(name="MIT License"),
        ),
        public=True,
        permission_classes=(permissions.AllowAny,),
    )

urlpatterns = [
    path('', RedirectView.as_view(url='/admin/', permanent=False)),
    
    path('admin/', admin.site.urls),
    
    path('api/accounts/', include('accounts.urls')),
    path('api/newsletter/', include('newsletter.urls')),
    path('api/jobs/', include('jobs.urls')),
    
    path('api/ai/', include('core.ai_urls')),
]

if SWAGGER_AVAILABLE:
    urlpatterns += [
        path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='api-docs-swagger'),
        path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='api-docs-redoc'),
        path('api/schema.json', schema_view.without_ui(cache_timeout=0), name='api-schema-json'),
    ]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
    try:
        import debug_toolbar
        urlpatterns = [
            path('__debug__/', include(debug_toolbar.urls)),
        ] + urlpatterns
    except ImportError:
        pass  # Debug toolbar not installed - no problem
