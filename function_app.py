import azure.functions as func
from azure.functions import AsgiMiddleware

from app.main import app as fastapi_app

app = func.FunctionApp()

# Adaptador que permite ejecutar FastAPI (ASGI) dentro de Azure Functions
asgi_middleware = AsgiMiddleware(fastapi_app)


# Ruta "comodín" para redirigir todas las peticiones a FastAPI
@app.route(
    route="/{*route}",
    methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
    auth_level=func.AuthLevel.ANONYMOUS,
)
def fastapi_proxy(req: func.HttpRequest, context: func.Context) -> func.HttpResponse:
    """
    Función HTTP que reenvía todas las rutas a FastAPI usando AsgiMiddleware.
    """
    return asgi_middleware.handle(req, context)
    # return await asgi_middleware.handle_async(req, context)
