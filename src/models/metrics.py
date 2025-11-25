"""
SaaS growth metrics models and calculations.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class SaaSMetrics:
    """
    Key SaaS metrics for tracking growth experiment impact.
    """

    # Revenue Metrics
    mrr: Optional[float] = None  # Monthly Recurring Revenue
    arr: Optional[float] = None  # Annual Recurring Revenue
    net_revenue_retention: Optional[float] = None  # NRR %

    # Customer Metrics
    total_customers: Optional[int] = None
    new_customers: Optional[int] = None
    churned_customers: Optional[int] = None
    churn_rate: Optional[float] = None  # %

    # Acquisition Metrics
    customer_acquisition_cost: Optional[float] = None  # CAC
    customer_lifetime_value: Optional[float] = None  # LTV

    # Conversion Metrics
    visitors: Optional[int] = None
    signups: Optional[int] = None
    activated_users: Optional[int] = None
    paying_customers: Optional[int] = None

    # Calculated Properties
    @property
    def visitor_to_signup_rate(self) -> Optional[float]:
        """Calculate visitor to signup conversion rate."""
        if self.visitors and self.signups and self.visitors > 0:
            return (self.signups / self.visitors) * 100
        return None

    @property
    def signup_to_activation_rate(self) -> Optional[float]:
        """Calculate signup to activation conversion rate."""
        if self.signups and self.activated_users and self.signups > 0:
            return (self.activated_users / self.signups) * 100
        return None

    @property
    def activation_to_paying_rate(self) -> Optional[float]:
        """Calculate activation to paying conversion rate."""
        if self.activated_users and self.paying_customers and self.activated_users > 0:
            return (self.paying_customers / self.activated_users) * 100
        return None

    @property
    def ltv_cac_ratio(self) -> Optional[float]:
        """Calculate LTV:CAC ratio. Should be 3:1 or higher."""
        if self.customer_lifetime_value and self.customer_acquisition_cost and self.customer_acquisition_cost > 0:
            return self.customer_lifetime_value / self.customer_acquisition_cost
        return None

    @property
    def arr_from_mrr(self) -> Optional[float]:
        """Calculate ARR from MRR if not provided."""
        if self.arr:
            return self.arr
        if self.mrr:
            return self.mrr * 12
        return None

    def calculate_churn_rate(self, start_customers: int, end_customers: int, new_customers: int) -> float:
        """
        Calculate churn rate for a period.

        Args:
            start_customers: Customers at start of period
            end_customers: Customers at end of period
            new_customers: New customers acquired during period

        Returns:
            Churn rate as percentage
        """
        if start_customers == 0:
            return 0.0

        churned = start_customers + new_customers - end_customers
        churn_rate = (churned / start_customers) * 100
        self.churn_rate = churn_rate
        return churn_rate

    def calculate_ltv_simple(self, avg_revenue_per_user: float, avg_customer_lifespan_months: float) -> float:
        """
        Calculate simple LTV.

        Args:
            avg_revenue_per_user: Average monthly revenue per user
            avg_customer_lifespan_months: Average customer lifespan in months

        Returns:
            Customer Lifetime Value
        """
        ltv = avg_revenue_per_user * avg_customer_lifespan_months
        self.customer_lifetime_value = ltv
        return ltv

    def calculate_cac(self, total_sales_marketing_spend: float, new_customers_acquired: int) -> float:
        """
        Calculate Customer Acquisition Cost.

        Args:
            total_sales_marketing_spend: Total spent on sales and marketing
            new_customers_acquired: Number of new customers acquired

        Returns:
            Customer Acquisition Cost
        """
        if new_customers_acquired == 0:
            return 0.0

        cac = total_sales_marketing_spend / new_customers_acquired
        self.customer_acquisition_cost = cac
        return cac

    def calculate_nrr(
        self,
        start_mrr: float,
        expansion_mrr: float,
        contraction_mrr: float,
        churned_mrr: float
    ) -> float:
        """
        Calculate Net Revenue Retention.

        Args:
            start_mrr: MRR at start of period
            expansion_mrr: Additional revenue from existing customers
            contraction_mrr: Lost revenue from downgrades
            churned_mrr: Revenue lost from churned customers

        Returns:
            NRR as percentage
        """
        if start_mrr == 0:
            return 0.0

        end_mrr = start_mrr + expansion_mrr - contraction_mrr - churned_mrr
        nrr = (end_mrr / start_mrr) * 100
        self.net_revenue_retention = nrr
        return nrr

    def health_check(self) -> dict[str, str]:
        """
        Evaluate metric health against industry benchmarks.

        Returns:
            Dictionary with metric names and health status (good/warning/critical)
        """
        health = {}

        # Churn Rate (B2B SaaS average: 3.5%)
        if self.churn_rate is not None:
            if self.churn_rate <= 3.5:
                health["churn_rate"] = "good"
            elif self.churn_rate <= 5:
                health["churn_rate"] = "warning"
            else:
                health["churn_rate"] = "critical"

        # LTV:CAC Ratio (should be 3:1 or higher)
        if self.ltv_cac_ratio is not None:
            if self.ltv_cac_ratio >= 3:
                health["ltv_cac_ratio"] = "good"
            elif self.ltv_cac_ratio >= 2:
                health["ltv_cac_ratio"] = "warning"
            else:
                health["ltv_cac_ratio"] = "critical"

        # NRR (above 120% is excellent)
        if self.net_revenue_retention is not None:
            if self.net_revenue_retention >= 120:
                health["nrr"] = "good"
            elif self.net_revenue_retention >= 100:
                health["nrr"] = "warning"
            else:
                health["nrr"] = "critical"

        return health

    def to_dict(self) -> dict:
        """Convert metrics to dictionary."""
        return {
            "mrr": self.mrr,
            "arr": self.arr_from_mrr,
            "net_revenue_retention": self.net_revenue_retention,
            "total_customers": self.total_customers,
            "new_customers": self.new_customers,
            "churned_customers": self.churned_customers,
            "churn_rate": self.churn_rate,
            "customer_acquisition_cost": self.customer_acquisition_cost,
            "customer_lifetime_value": self.customer_lifetime_value,
            "ltv_cac_ratio": self.ltv_cac_ratio,
            "visitors": self.visitors,
            "signups": self.signups,
            "activated_users": self.activated_users,
            "paying_customers": self.paying_customers,
            "visitor_to_signup_rate": self.visitor_to_signup_rate,
            "signup_to_activation_rate": self.signup_to_activation_rate,
            "activation_to_paying_rate": self.activation_to_paying_rate,
            "health_check": self.health_check()
        }
