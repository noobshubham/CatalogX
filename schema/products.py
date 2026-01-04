from pydantic import BaseModel, Field, AnyUrl, field_validator, model_validator, computed_field, EmailStr
from typing import Annotated, Literal, Optional, List, Dict
from uuid import UUID, uuid4
from datetime import datetime

ALLOWED_SELLER_DOMAINS = {
    "seller.com",
    "ecom.com",
    "shop.com",
    "marketplace.com",
    "store.com",
    "mistore.in",
    "realmeofficial.in",
    "samsungindia.in",
    "lenovostore.in",
    "hpworld.in",
    "applestoreindia.in",
    "dellexclusive.in",
    "sonycenter.in",
    "oneplusstore.in",
    "asusexclusive.in",
}

# Create Pydantic

class Seller(BaseModel):
    seller_id: UUID
    name: Annotated[str, Field(min_length=2, max_length=30, 
                               title='Seller Name',description="Name of the Seller", examples=["Realme", "FakePhone"]),]
    email: EmailStr
    website: AnyUrl

    @field_validator("email", mode="after")
    @classmethod
    def validate_seller_email_domain(cls, value: EmailStr):
        domain = str(value).split('@')[-1].lower()
        if domain not in ALLOWED_SELLER_DOMAINS:
            raise ValueError(f"Seller email domain must be one of: {', '.join(ALLOWED_SELLER_DOMAINS)}")
        return value


class Dimensions_CM(BaseModel):
    length: Annotated[float, Field(ge=2, lt=10,
                               title="length in cm", description="dimensions cm",)]
    width: Annotated[float, Field(ge=2, lt=10,
                               title="width in cm", description="dimensions cm",)]
    height: Annotated[float, Field(ge=2, lt=10,
                               title="height in cm", description="dimensions cm",)]
    

class Product(BaseModel):
    id: UUID
    sku: Annotated[str, Field(min_length=6, max_length=20,title='SKU', description="Stock Keeping Unit", examples=["REAL-135GB-002", "FAKE-256GB-009"], strict=True)]
    name: Annotated[str, Field(min_length=3, max_length=30, description="Name of the product", examples=["Realme 135GB", "FakePhone 256GB"])]
    description: Annotated[str, Field(min_length=30, max_length=100, description="Description of the product")]
    category: Annotated[str, Field(min_length=3, max_length=20, description="Category of the product", examples=["Mobile", "Laptop", "Tablet"])]
    brand: Annotated[str, Field(min_length=2, max_length=10, description="Brand of the product", examples=["Realme", "FakeTech"])]
    price: Annotated[float, Field(gt=0, strict=True, description="Price of the product in INR", )]
    currency: Literal["INR"] = "INR"
    discount_percent: Annotated[int, Field(ge=0, le=90, description="Discount in percent (0-90)"), ] = 0
    stock: Annotated[int, Field(ge=0, description="Available stock (>=0)")]
    is_active: Annotated[bool, Field(description="Is product active?")]
    rating: Annotated[
        float,
        Field(ge=0, le=5, strict=True, description="Rating out of 5"),
    ]
    tags: Annotated[Optional[List[str]], Field(default=None, max_length=10, description="Up to 10 tags for the product")]
    image_urls: Annotated[List[AnyUrl], Field(min_length=1, description="atleast one image URL of the product")]
    dimensions_cm: Dimensions_CM
    seller: Seller
    created_at: datetime

    @field_validator("sku", mode="after")
    @classmethod
    def validate_sku_format(cls, value: str):
        if "-" not in value:
            raise ValueError("SKU must contain hyphens (-) to separate sections")
        
        last = value.split("-")[-1]
        if not (len(last) == 3 and last.isdigit()):
            raise ValueError("SKU must end with a 3-digit number")
        return value
        
    @model_validator(mode="after")
    def validate_business_rules(cls, model: "Product"):
        if (model.stock == 0 and model.is_active is True):
            raise ValueError("If stock is 0, is_active must be false")
        
        if (model.discount_percent > 0 and model.rating == 0):
            raise ValueError("Discounted products must have a rating (rating != 0)")
        
        return model
    
    @computed_field
    @property
    def final_price(self) -> float:
        return round(self.price * (1 - self.discount_percent / 100), 2)
    
    @computed_field
    @property
    def volume_cm3(self) -> float:
        return round(self.dimensions_cm.length * self.dimensions_cm.width * self.dimensions_cm.height, 2)
    

# Update Pydantic


class SellerUpdate(BaseModel):
    name: Optional[str] = Field(min_length=2, max_length=30, 
                               title='Seller Name',description="Name of the Seller", examples=["Realme", "FakePhone"])
    email: Optional[EmailStr]
    website: Optional[AnyUrl]

    @field_validator("email", mode="after")
    @classmethod
    def validate_seller_email_domain(cls, value: EmailStr):
        domain = str(value).split('@')[-1].lower()
        if domain not in ALLOWED_SELLER_DOMAINS:
            raise ValueError(f"Seller email domain must be one of: {', '.join(ALLOWED_SELLER_DOMAINS)}")
        return value


class Dimensions_CMUpdate(BaseModel):
    length: Optional[float] = Field(ge=2, lt=10,
                               title="length", description="length",)
    width: Optional[float] = Field(ge=2, lt=10,
                               title="width", description="width",)
    height: Optional[float] = Field(ge=2, lt=10,
                               title="height", description="heigth",)
    

class ProductsUpdate(BaseModel):
    name: Optional[str] = Field(min_length=3, max_length=30, description="Name of the product", examples=["Realme 135GB", "FakePhone 256GB"])
    description: Optional[str] = Field(min_length=30, max_length=200, description="Description of the product")
    category: Optional[str] = Field(min_length=3, max_length=20, description="Category of the product", examples=["Mobile", "Laptop", "Tablet"])
    brand: Optional[str] = Field(min_length=2, max_length=10, description="Brand of the product", examples=["Realme", "FakeTech"])
    price: Optional[float] = Field(gt=0, description="Price of the product in INR", )
    currency: Optional[Literal["INR"]]
    discount_percent: Optional[int] = Field(ge=0, le=90, description="Discount in percent (0-90)")
    stock: Optional[int] = Field(ge=0)
    is_active: Optional[bool]
    rating: Optional[float] = Field(ge=0, le=5)
    tags: Optional[List[str]] = Field(default=None, max_length=10, description="Up to 10 tags for the product")
    image_urls: Optional[List[AnyUrl]]
    # dimension_cm: Optional[Dimensions_CMUpdate]
    seller: Optional[SellerUpdate]
    
    @model_validator(mode="after")
    def validate_business_rules(cls, model: "ProductsUpdate"):
        if (model.stock == 0 and model.is_active is True):
            raise ValueError("If stock is 0, is_active must be false")
        
        if (model.discount_percent > 0 and model.rating == 0):
            raise ValueError("Discounted products must have a rating (rating != 0)")
        
        return model
    
    @computed_field
    @property
    def final_price(self) -> float:
        return round(self.price * (1 - self.discount_percent / 100), 2)
    
    # @computed_field
    # @property
    # def volume_cm3(self) -> float:
    #     return round(self.dimension_cm.length * self.dimension_cm.width * self.dimension_cm.height, 2)
    
