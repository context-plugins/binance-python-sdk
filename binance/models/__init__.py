from . import enums, unions
from .account import Account, AccountDict
from .account_profit import AccountProfit, AccountProfitDict
from .account_profit_data import AccountProfitData, AccountProfitDataDict
from .agg_trade import AggTrade, AggTradeDict
from .api_v3_account_commission_response import ApiV3AccountCommissionResponse, ApiV3AccountCommissionResponseDict
from .api_v3_all_order_list_response import ApiV3AllOrderListResponse, ApiV3AllOrderListResponseDict
from .api_v3_avg_price_response import ApiV3AvgPriceResponse, ApiV3AvgPriceResponseDict
from .api_v3_depth_response import ApiV3DepthResponse, ApiV3DepthResponseDict
from .api_v3_exchange_info_response import ApiV3ExchangeInfoResponse, ApiV3ExchangeInfoResponseDict
from .api_v3_my_allocations_response import ApiV3MyAllocationsResponse, ApiV3MyAllocationsResponseDict
from .api_v3_my_prevented_matches_response import ApiV3MyPreventedMatchesResponse, ApiV3MyPreventedMatchesResponseDict
from .api_v3_open_order_list_response import ApiV3OpenOrderListResponse, ApiV3OpenOrderListResponseDict
from .api_v3_order_cancel_replace_response import ApiV3OrderCancelReplaceResponse, ApiV3OrderCancelReplaceResponseDict
from .api_v3_order_list_oco_response import ApiV3OrderListOcoResponse, ApiV3OrderListOcoResponseDict
from .api_v3_order_list_oto_response import ApiV3OrderListOtoResponse, ApiV3OrderListOtoResponseDict
from .api_v3_order_list_otoco_response import ApiV3OrderListOtocoResponse, ApiV3OrderListOtocoResponseDict
from .api_v3_order_list_response import ApiV3OrderListResponse, ApiV3OrderListResponseDict
from .api_v3_rate_limit_order_response import ApiV3RateLimitOrderResponse, ApiV3RateLimitOrderResponseDict
from .api_v3_sor_order_response import ApiV3SorOrderResponse, ApiV3SorOrderResponseDict
from .api_v3_ticker_response import ApiV3TickerResponse, ApiV3TickerResponseDict
from .api_v3_time_response import ApiV3TimeResponse, ApiV3TimeResponseDict
from .api_v3_user_data_stream_response import ApiV3UserDataStreamResponse, ApiV3UserDataStreamResponseDict
from .asset import Asset, AssetDict
from .asset_allocation import AssetAllocation, AssetAllocationDict
from .asset_allocation_sapi_v1_lending_auto_invest_index_user_summary_response import (
    AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponse,
    AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponseDict,
)
from .asset_data import AssetData, AssetDataDict
from .asset_with_asset import AssetWithAsset, AssetWithAssetDict
from .assets import Assets, AssetsDict
from .assets_data import AssetsData, AssetsDataDict
from .assets_sapi_v1_sub_account_futures_account_response import (
    AssetsSapiV1SubAccountFuturesAccountResponse,
    AssetsSapiV1SubAccountFuturesAccountResponseDict,
)
from .auto_invest_asset_list import AutoInvestAssetList, AutoInvestAssetListDict
from .balance import Balance, BalanceDict
from .balance_sapi_v3_sub_account_assets_response import (
    BalanceSapiV3SubAccountAssetsResponse,
    BalanceSapiV3SubAccountAssetsResponseDict,
)
from .base_asset import BaseAsset, BaseAssetDict
from .bnb_burn_status import BnbBurnStatus, BnbBurnStatusDict
from .book_ticker import BookTicker, BookTickerDict
from .bracket import Bracket, BracketDict
from .btcusdt import Btcusdt, BtcusdtDict
from .cancel_response import CancelResponse, CancelResponseDict
from .canceled_margin_order_detail import CanceledMarginOrderDetail, CanceledMarginOrderDetailDict
from .collateral import Collateral, CollateralDict
from .collateral_info import CollateralInfo, CollateralInfoDict
from .commission_rates import CommissionRates, CommissionRatesDict
from .config_detail import ConfigDetail, ConfigDetailDict
from .ctr import Ctr, CtrDict
from .current_basket import CurrentBasket, CurrentBasketDict
from .data import Data, DataDict
from .data_data_sapi_v1_rebate_tax_query_response import (
    DataDataSapiV1RebateTaxQueryResponse,
    DataDataSapiV1RebateTaxQueryResponseDict,
)
from .data_sapi_v1_account_api_trading_status_response import (
    DataSapiV1AccountApiTradingStatusResponse,
    DataSapiV1AccountApiTradingStatusResponseDict,
)
from .data_sapi_v1_c2_c_order_match_list_user_order_history_response import (
    DataSapiV1C2COrderMatchListUserOrderHistoryResponse,
    DataSapiV1C2COrderMatchListUserOrderHistoryResponseDict,
)
from .data_sapi_v1_copy_trading_futures_lead_symbol_response import (
    DataSapiV1CopyTradingFuturesLeadSymbolResponse,
    DataSapiV1CopyTradingFuturesLeadSymbolResponseDict,
)
from .data_sapi_v1_copy_trading_futures_user_status_response import (
    DataSapiV1CopyTradingFuturesUserStatusResponse,
    DataSapiV1CopyTradingFuturesUserStatusResponseDict,
)
from .data_sapi_v1_fiat_orders_response import DataSapiV1FiatOrdersResponse, DataSapiV1FiatOrdersResponseDict
from .data_sapi_v1_fiat_payments_response import DataSapiV1FiatPaymentsResponse, DataSapiV1FiatPaymentsResponseDict
from .data_sapi_v1_futures_hist_data_link_response import (
    DataSapiV1FuturesHistDataLinkResponse,
    DataSapiV1FuturesHistDataLinkResponseDict,
)
from .data_sapi_v1_giftcard_buy_code_token_limit_response import (
    DataSapiV1GiftcardBuyCodeTokenLimitResponse,
    DataSapiV1GiftcardBuyCodeTokenLimitResponseDict,
)
from .data_sapi_v1_giftcard_redeem_code_response import (
    DataSapiV1GiftcardRedeemCodeResponse,
    DataSapiV1GiftcardRedeemCodeResponseDict,
)
from .data_sapi_v1_giftcard_verify_response import (
    DataSapiV1GiftcardVerifyResponse,
    DataSapiV1GiftcardVerifyResponseDict,
)
from .data_sapi_v1_margin_isolated_margin_data_response import (
    DataSapiV1MarginIsolatedMarginDataResponse,
    DataSapiV1MarginIsolatedMarginDataResponseDict,
)
from .data_sapi_v1_mining_hash_transfer_config_details_list_response import (
    DataSapiV1MiningHashTransferConfigDetailsListResponse,
    DataSapiV1MiningHashTransferConfigDetailsListResponseDict,
)
from .data_sapi_v1_mining_hash_transfer_profit_details_response import (
    DataSapiV1MiningHashTransferProfitDetailsResponse,
    DataSapiV1MiningHashTransferProfitDetailsResponseDict,
)
from .data_sapi_v1_mining_payment_list_response import (
    DataSapiV1MiningPaymentListResponse,
    DataSapiV1MiningPaymentListResponseDict,
)
from .data_sapi_v1_mining_payment_other_response import (
    DataSapiV1MiningPaymentOtherResponse,
    DataSapiV1MiningPaymentOtherResponseDict,
)
from .data_sapi_v1_mining_payment_uid_response import (
    DataSapiV1MiningPaymentUidResponse,
    DataSapiV1MiningPaymentUidResponseDict,
)
from .data_sapi_v1_mining_pub_algo_list_response import (
    DataSapiV1MiningPubAlgoListResponse,
    DataSapiV1MiningPubAlgoListResponseDict,
)
from .data_sapi_v1_mining_pub_coin_list_response import (
    DataSapiV1MiningPubCoinListResponse,
    DataSapiV1MiningPubCoinListResponseDict,
)
from .data_sapi_v1_mining_statistics_user_list_response import (
    DataSapiV1MiningStatisticsUserListResponse,
    DataSapiV1MiningStatisticsUserListResponseDict,
)
from .data_sapi_v1_mining_statistics_user_status_response import (
    DataSapiV1MiningStatisticsUserStatusResponse,
    DataSapiV1MiningStatisticsUserStatusResponseDict,
)
from .data_sapi_v1_mining_worker_detail_response import (
    DataSapiV1MiningWorkerDetailResponse,
    DataSapiV1MiningWorkerDetailResponseDict,
)
from .data_sapi_v1_mining_worker_list_response import (
    DataSapiV1MiningWorkerListResponse,
    DataSapiV1MiningWorkerListResponseDict,
)
from .data_sapi_v1_pay_transactions_response import (
    DataSapiV1PayTransactionsResponse,
    DataSapiV1PayTransactionsResponseDict,
)
from .data_sapi_v1_rebate_tax_query_response import (
    DataSapiV1RebateTaxQueryResponse,
    DataSapiV1RebateTaxQueryResponseDict,
)
from .data_snapshot_vo import DataSnapshotVo, DataSnapshotVoDict
from .data_snapshot_vo_sapi_v1_managed_subaccount_fetch_future_asset_response import (
    DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse,
    DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict,
)
from .data_snapshot_vo_snapshot_futures import DataSnapshotVoSnapshotFutures, DataSnapshotVoSnapshotFuturesDict
from .data_with_reference_no import DataWithReferenceNo, DataWithReferenceNoDict
from .day_ticker import DayTicker, DayTickerDict
from .delivery_account_summary_resp import DeliveryAccountSummaryResp, DeliveryAccountSummaryRespDict
from .delivery_position_risk_vo import DeliveryPositionRiskVo, DeliveryPositionRiskVoDict
from .detail import Detail, DetailDict
from .detail_one_time_transaction_trade import DetailOneTimeTransactionTrade, DetailOneTimeTransactionTradeDict
from .detail_plan import DetailPlan, DetailPlanDict
from .detail_row import DetailRow, DetailRowDict
from .detail_sapi_v1_lending_auto_invest_index_user_summary_response import (
    DetailSapiV1LendingAutoInvestIndexUserSummaryResponse,
    DetailSapiV1LendingAutoInvestIndexUserSummaryResponseDict,
)
from .detail_with_target_asset import DetailWithTargetAsset, DetailWithTargetAssetDict
from .discount import Discount, DiscountDict
from .error import Error, ErrorDict
from .error_error import ErrorError, ErrorErrorDict
from .exchange_rates import ExchangeRates, ExchangeRatesDict
from .extend import Extend, ExtendDict
from .fill import Fill, FillDict
from .fill_api_v3_sor_order_response import FillApiV3SorOrderResponse, FillApiV3SorOrderResponseDict
from .filter import Filter, FilterDict
from .funds_detail import FundsDetail, FundsDetailDict
from .future_account_resp import FutureAccountResp, FutureAccountRespDict
from .future_account_summary_resp import FutureAccountSummaryResp, FutureAccountSummaryRespDict
from .future_position_risk_vo import FuturePositionRiskVo, FuturePositionRiskVoDict
from .hashrate_data import HashrateData, HashrateDataDict
from .holdings import Holdings, HoldingsDict
from .indicators import Indicators, IndicatorsDict
from .isolated_margin_account_info import IsolatedMarginAccountInfo, IsolatedMarginAccountInfoDict
from .list_model import ListModel, ListModelDict
from .list_sapi_v1_convert_limit_query_open_orders_response import (
    ListSapiV1ConvertLimitQueryOpenOrdersResponse,
    ListSapiV1ConvertLimitQueryOpenOrdersResponseDict,
)
from .list_sapi_v1_convert_trade_flow_response import (
    ListSapiV1ConvertTradeFlowResponse,
    ListSapiV1ConvertTradeFlowResponseDict,
)
from .list_sapi_v1_dci_product_list_response import (
    ListSapiV1DciProductListResponse,
    ListSapiV1DciProductListResponseDict,
)
from .list_sapi_v1_dci_product_positions_response import (
    ListSapiV1DciProductPositionsResponse,
    ListSapiV1DciProductPositionsResponseDict,
)
from .list_sapi_v1_nft_history_deposit_response import (
    ListSapiV1NftHistoryDepositResponse,
    ListSapiV1NftHistoryDepositResponseDict,
)
from .list_sapi_v1_nft_history_transactions_response import (
    ListSapiV1NftHistoryTransactionsResponse,
    ListSapiV1NftHistoryTransactionsResponseDict,
)
from .list_sapi_v1_nft_history_withdraw_response import (
    ListSapiV1NftHistoryWithdrawResponse,
    ListSapiV1NftHistoryWithdrawResponseDict,
)
from .list_sapi_v1_nft_user_get_asset_response import (
    ListSapiV1NftUserGetAssetResponse,
    ListSapiV1NftUserGetAssetResponseDict,
)
from .manager_sub_transfer_history_vo import ManagerSubTransferHistoryVo, ManagerSubTransferHistoryVoDict
from .manager_sub_transfer_history_vo_sapi_v1_managed_subaccount_query_trans_log_response import (
    ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponse,
    ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponseDict,
)
from .manager_sub_user_info_vo_list import ManagerSubUserInfoVoList, ManagerSubUserInfoVoListDict
from .margin_oco_order import MarginOcoOrder, MarginOcoOrderDict
from .margin_order import MarginOrder, MarginOrderDict
from .margin_order_detail import MarginOrderDetail, MarginOrderDetailDict
from .margin_order_response_ack import MarginOrderResponseAck, MarginOrderResponseAckDict
from .margin_order_response_full import MarginOrderResponseFull, MarginOrderResponseFullDict
from .margin_order_response_result import MarginOrderResponseResult, MarginOrderResponseResultDict
from .margin_trade import MarginTrade, MarginTradeDict
from .margin_trade_coeff_vo import MarginTradeCoeffVo, MarginTradeCoeffVoDict
from .margin_transfer_details import MarginTransferDetails, MarginTransferDetailsDict
from .margin_user_asset_vo_list import MarginUserAssetVoList, MarginUserAssetVoListDict
from .my_trade import MyTrade, MyTradeDict
from .network_list import NetworkList, NetworkListDict
from .new_order_response import NewOrderResponse, NewOrderResponseDict
from .oco_order import OcoOrder, OcoOrderDict
from .order import Order, OrderDict
from .order_details import OrderDetails, OrderDetailsDict
from .order_report import OrderReport, OrderReportDict
from .order_report_api_v3_order_list_oco_response import (
    OrderReportApiV3OrderListOcoResponse,
    OrderReportApiV3OrderListOcoResponseDict,
)
from .order_report_margin_oco_order import OrderReportMarginOcoOrder, OrderReportMarginOcoOrderDict
from .order_report_sapi_v1_margin_order_oco_response import (
    OrderReportSapiV1MarginOrderOcoResponse,
    OrderReportSapiV1MarginOrderOcoResponseDict,
)
from .order_report_with_working_time import OrderReportWithWorkingTime, OrderReportWithWorkingTimeDict
from .order_report_without_orig_client_order_id import (
    OrderReportWithoutOrigClientOrderId,
    OrderReportWithoutOrigClientOrderIdDict,
)
from .order_response_ack import OrderResponseAck, OrderResponseAckDict
from .order_response_full import OrderResponseFull, OrderResponseFullDict
from .order_response_result import OrderResponseResult, OrderResponseResultDict
from .order_with_algo_id import OrderWithAlgoId, OrderWithAlgoIdDict
from .order_with_algo_id_without_position_side import (
    OrderWithAlgoIdWithoutPositionSide,
    OrderWithAlgoIdWithoutPositionSideDict,
)
from .order_without_orig_client_order_id import OrderWithoutOrigClientOrderId, OrderWithoutOrigClientOrderIdDict
from .other_profit import OtherProfit, OtherProfitDict
from .payer_info import PayerInfo, PayerInfoDict
from .plan import Plan, PlanDict
from .plan_sapi_v1_lending_auto_invest_plan_id_response import (
    PlanSapiV1LendingAutoInvestPlanIdResponse,
    PlanSapiV1LendingAutoInvestPlanIdResponseDict,
)
from .position import Position, PositionDict
from .position_data import PositionData, PositionDataDict
from .price_ticker import PriceTicker, PriceTickerDict
from .profit import Profit, ProfitDict
from .profit_today import ProfitToday, ProfitTodayDict
from .profit_transfer_detail import ProfitTransferDetail, ProfitTransferDetailDict
from .profit_yesterday import ProfitYesterday, ProfitYesterdayDict
from .quota import Quota, QuotaDict
from .quote_asset import QuoteAsset, QuoteAssetDict
from .rate_limit import RateLimit, RateLimitDict
from .receiver_info import ReceiverInfo, ReceiverInfoDict
from .repayment_info import RepaymentInfo, RepaymentInfoDict
from .repayment_info2 import RepaymentInfo2, RepaymentInfo2Dict
from .roi_and_dimension_type_list import RoiAndDimensionTypeList, RoiAndDimensionTypeListDict
from .row import Row, RowDict
from .row_sapi_v1_asset_asset_dividend_response import (
    RowSapiV1AssetAssetDividendResponse,
    RowSapiV1AssetAssetDividendResponseDict,
)
from .row_sapi_v1_asset_convert_transfer_query_by_page_response import (
    RowSapiV1AssetConvertTransferQueryByPageResponse,
    RowSapiV1AssetConvertTransferQueryByPageResponseDict,
)
from .row_sapi_v1_asset_custody_transfer_history_response import (
    RowSapiV1AssetCustodyTransferHistoryResponse,
    RowSapiV1AssetCustodyTransferHistoryResponseDict,
)
from .row_sapi_v1_asset_ledger_transfer_cloud_mining_query_by_page_response import (
    RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponse,
    RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict,
)
from .row_sapi_v1_asset_transfer_response import RowSapiV1AssetTransferResponse, RowSapiV1AssetTransferResponseDict
from .row_sapi_v1_eth_staking_eth_history_rate_history_response import (
    RowSapiV1EthStakingEthHistoryRateHistoryResponse,
    RowSapiV1EthStakingEthHistoryRateHistoryResponseDict,
)
from .row_sapi_v1_eth_staking_eth_history_redemption_history_response import (
    RowSapiV1EthStakingEthHistoryRedemptionHistoryResponse,
    RowSapiV1EthStakingEthHistoryRedemptionHistoryResponseDict,
)
from .row_sapi_v1_eth_staking_eth_history_rewards_history_response import (
    RowSapiV1EthStakingEthHistoryRewardsHistoryResponse,
    RowSapiV1EthStakingEthHistoryRewardsHistoryResponseDict,
)
from .row_sapi_v1_eth_staking_eth_history_staking_history_response import (
    RowSapiV1EthStakingEthHistoryStakingHistoryResponse,
    RowSapiV1EthStakingEthHistoryStakingHistoryResponseDict,
)
from .row_sapi_v1_eth_staking_eth_history_wbeth_rewards_history_response import (
    RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponse,
    RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict,
)
from .row_sapi_v1_futures_transfer_response import (
    RowSapiV1FuturesTransferResponse,
    RowSapiV1FuturesTransferResponseDict,
)
from .row_sapi_v1_loan_borrow_history_response import (
    RowSapiV1LoanBorrowHistoryResponse,
    RowSapiV1LoanBorrowHistoryResponseDict,
)
from .row_sapi_v1_loan_collateral_data_response import (
    RowSapiV1LoanCollateralDataResponse,
    RowSapiV1LoanCollateralDataResponseDict,
)
from .row_sapi_v1_loan_customize_margin_call_response import (
    RowSapiV1LoanCustomizeMarginCallResponse,
    RowSapiV1LoanCustomizeMarginCallResponseDict,
)
from .row_sapi_v1_loan_loanable_data_response import (
    RowSapiV1LoanLoanableDataResponse,
    RowSapiV1LoanLoanableDataResponseDict,
)
from .row_sapi_v1_loan_ltv_adjustment_history_response import (
    RowSapiV1LoanLtvAdjustmentHistoryResponse,
    RowSapiV1LoanLtvAdjustmentHistoryResponseDict,
)
from .row_sapi_v1_loan_ongoing_orders_response import (
    RowSapiV1LoanOngoingOrdersResponse,
    RowSapiV1LoanOngoingOrdersResponseDict,
)
from .row_sapi_v1_loan_repay_history_response import (
    RowSapiV1LoanRepayHistoryResponse,
    RowSapiV1LoanRepayHistoryResponseDict,
)
from .row_sapi_v1_loan_vip_collateral_account_response import (
    RowSapiV1LoanVipCollateralAccountResponse,
    RowSapiV1LoanVipCollateralAccountResponseDict,
)
from .row_sapi_v1_loan_vip_collateral_data_response import (
    RowSapiV1LoanVipCollateralDataResponse,
    RowSapiV1LoanVipCollateralDataResponseDict,
)
from .row_sapi_v1_loan_vip_loanable_data_response import (
    RowSapiV1LoanVipLoanableDataResponse,
    RowSapiV1LoanVipLoanableDataResponseDict,
)
from .row_sapi_v1_loan_vip_ongoing_orders_response import (
    RowSapiV1LoanVipOngoingOrdersResponse,
    RowSapiV1LoanVipOngoingOrdersResponseDict,
)
from .row_sapi_v1_loan_vip_repay_history_response import (
    RowSapiV1LoanVipRepayHistoryResponse,
    RowSapiV1LoanVipRepayHistoryResponseDict,
)
from .row_sapi_v1_loan_vip_request_data_response import (
    RowSapiV1LoanVipRequestDataResponse,
    RowSapiV1LoanVipRequestDataResponseDict,
)
from .row_sapi_v1_margin_borrow_repay_response import (
    RowSapiV1MarginBorrowRepayResponse,
    RowSapiV1MarginBorrowRepayResponseDict,
)
from .row_sapi_v1_margin_exchange_small_liability_history_response import (
    RowSapiV1MarginExchangeSmallLiabilityHistoryResponse,
    RowSapiV1MarginExchangeSmallLiabilityHistoryResponseDict,
)
from .row_sapi_v1_margin_force_liquidation_rec_response import (
    RowSapiV1MarginForceLiquidationRecResponse,
    RowSapiV1MarginForceLiquidationRecResponseDict,
)
from .row_sapi_v1_margin_interest_history_response import (
    RowSapiV1MarginInterestHistoryResponse,
    RowSapiV1MarginInterestHistoryResponseDict,
)
from .row_sapi_v1_margin_transfer_response import RowSapiV1MarginTransferResponse, RowSapiV1MarginTransferResponseDict
from .row_sapi_v1_simple_earn_flexible_history_collateral_record_response import (
    RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict,
)
from .row_sapi_v1_simple_earn_flexible_history_rate_history_response import (
    RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponse,
    RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict,
)
from .row_sapi_v1_simple_earn_flexible_history_redemption_record_response import (
    RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict,
)
from .row_sapi_v1_simple_earn_flexible_history_rewards_record_response import (
    RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict,
)
from .row_sapi_v1_simple_earn_flexible_history_subscription_record_response import (
    RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse,
    RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict,
)
from .row_sapi_v1_simple_earn_flexible_list_response import (
    RowSapiV1SimpleEarnFlexibleListResponse,
    RowSapiV1SimpleEarnFlexibleListResponseDict,
)
from .row_sapi_v1_simple_earn_flexible_position_response import (
    RowSapiV1SimpleEarnFlexiblePositionResponse,
    RowSapiV1SimpleEarnFlexiblePositionResponseDict,
)
from .row_sapi_v1_simple_earn_locked_history_redemption_record_response import (
    RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponse,
    RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict,
)
from .row_sapi_v1_simple_earn_locked_history_rewards_record_response import (
    RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponse,
    RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict,
)
from .row_sapi_v1_simple_earn_locked_history_subscription_record_response import (
    RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponse,
    RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict,
)
from .row_sapi_v1_simple_earn_locked_list_response import (
    RowSapiV1SimpleEarnLockedListResponse,
    RowSapiV1SimpleEarnLockedListResponseDict,
)
from .row_sapi_v1_simple_earn_locked_position_response import (
    RowSapiV1SimpleEarnLockedPositionResponse,
    RowSapiV1SimpleEarnLockedPositionResponseDict,
)
from .row_sapi_v2_loan_flexible_borrow_history_response import (
    RowSapiV2LoanFlexibleBorrowHistoryResponse,
    RowSapiV2LoanFlexibleBorrowHistoryResponseDict,
)
from .row_sapi_v2_loan_flexible_collateral_data_response import (
    RowSapiV2LoanFlexibleCollateralDataResponse,
    RowSapiV2LoanFlexibleCollateralDataResponseDict,
)
from .row_sapi_v2_loan_flexible_loanable_data_response import (
    RowSapiV2LoanFlexibleLoanableDataResponse,
    RowSapiV2LoanFlexibleLoanableDataResponseDict,
)
from .row_sapi_v2_loan_flexible_ltv_adjustment_history_response import (
    RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponse,
    RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict,
)
from .row_sapi_v2_loan_flexible_ongoing_orders_response import (
    RowSapiV2LoanFlexibleOngoingOrdersResponse,
    RowSapiV2LoanFlexibleOngoingOrdersResponseDict,
)
from .row_sapi_v2_loan_flexible_repay_history_response import (
    RowSapiV2LoanFlexibleRepayHistoryResponse,
    RowSapiV2LoanFlexibleRepayHistoryResponseDict,
)
from .row_with_time import RowWithTime, RowWithTimeDict
from .sapi_v1_account_api_restrictions_response import (
    SapiV1AccountApiRestrictionsResponse,
    SapiV1AccountApiRestrictionsResponseDict,
)
from .sapi_v1_account_api_trading_status_response import (
    SapiV1AccountApiTradingStatusResponse,
    SapiV1AccountApiTradingStatusResponseDict,
)
from .sapi_v1_account_info_response import SapiV1AccountInfoResponse, SapiV1AccountInfoResponseDict
from .sapi_v1_account_status_response import SapiV1AccountStatusResponse, SapiV1AccountStatusResponseDict
from .sapi_v1_algo_futures_historical_orders_response import (
    SapiV1AlgoFuturesHistoricalOrdersResponse,
    SapiV1AlgoFuturesHistoricalOrdersResponseDict,
)
from .sapi_v1_algo_futures_new_order_twap_response import (
    SapiV1AlgoFuturesNewOrderTwapResponse,
    SapiV1AlgoFuturesNewOrderTwapResponseDict,
)
from .sapi_v1_algo_futures_new_order_vp_response import (
    SapiV1AlgoFuturesNewOrderVpResponse,
    SapiV1AlgoFuturesNewOrderVpResponseDict,
)
from .sapi_v1_algo_futures_open_orders_response import (
    SapiV1AlgoFuturesOpenOrdersResponse,
    SapiV1AlgoFuturesOpenOrdersResponseDict,
)
from .sapi_v1_algo_futures_order_response import SapiV1AlgoFuturesOrderResponse, SapiV1AlgoFuturesOrderResponseDict
from .sapi_v1_algo_futures_sub_orders_response import (
    SapiV1AlgoFuturesSubOrdersResponse,
    SapiV1AlgoFuturesSubOrdersResponseDict,
)
from .sapi_v1_algo_spot_historical_orders_response import (
    SapiV1AlgoSpotHistoricalOrdersResponse,
    SapiV1AlgoSpotHistoricalOrdersResponseDict,
)
from .sapi_v1_algo_spot_new_order_twap_response import (
    SapiV1AlgoSpotNewOrderTwapResponse,
    SapiV1AlgoSpotNewOrderTwapResponseDict,
)
from .sapi_v1_algo_spot_open_orders_response import (
    SapiV1AlgoSpotOpenOrdersResponse,
    SapiV1AlgoSpotOpenOrdersResponseDict,
)
from .sapi_v1_algo_spot_order_response import SapiV1AlgoSpotOrderResponse, SapiV1AlgoSpotOrderResponseDict
from .sapi_v1_algo_spot_sub_orders_response import SapiV1AlgoSpotSubOrdersResponse, SapiV1AlgoSpotSubOrdersResponseDict
from .sapi_v1_asset_asset_detail_response import SapiV1AssetAssetDetailResponse, SapiV1AssetAssetDetailResponseDict
from .sapi_v1_asset_asset_dividend_response import (
    SapiV1AssetAssetDividendResponse,
    SapiV1AssetAssetDividendResponseDict,
)
from .sapi_v1_asset_convert_transfer_query_by_page_response import (
    SapiV1AssetConvertTransferQueryByPageResponse,
    SapiV1AssetConvertTransferQueryByPageResponseDict,
)
from .sapi_v1_asset_convert_transfer_response import (
    SapiV1AssetConvertTransferResponse,
    SapiV1AssetConvertTransferResponseDict,
)
from .sapi_v1_asset_custody_transfer_history_response import (
    SapiV1AssetCustodyTransferHistoryResponse,
    SapiV1AssetCustodyTransferHistoryResponseDict,
)
from .sapi_v1_asset_dribblet_response import SapiV1AssetDribbletResponse, SapiV1AssetDribbletResponseDict
from .sapi_v1_asset_dust_btc_response import SapiV1AssetDustBtcResponse, SapiV1AssetDustBtcResponseDict
from .sapi_v1_asset_dust_response import SapiV1AssetDustResponse, SapiV1AssetDustResponseDict
from .sapi_v1_asset_get_funding_asset_response import (
    SapiV1AssetGetFundingAssetResponse,
    SapiV1AssetGetFundingAssetResponseDict,
)
from .sapi_v1_asset_ledger_transfer_cloud_mining_query_by_page_response import (
    SapiV1AssetLedgerTransferCloudMiningQueryByPageResponse,
    SapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict,
)
from .sapi_v1_asset_trade_fee_response import SapiV1AssetTradeFeeResponse, SapiV1AssetTradeFeeResponseDict
from .sapi_v1_asset_transfer_response import SapiV1AssetTransferResponse, SapiV1AssetTransferResponseDict
from .sapi_v1_asset_transfer_response_user_universal_transfer_user_data import (
    SapiV1AssetTransferResponseUserUniversalTransferUserData,
    SapiV1AssetTransferResponseUserUniversalTransferUserDataDict,
)
from .sapi_v1_asset_wallet_balance_response import (
    SapiV1AssetWalletBalanceResponse,
    SapiV1AssetWalletBalanceResponseDict,
)
from .sapi_v1_blvt_redeem_record_response import SapiV1BlvtRedeemRecordResponse, SapiV1BlvtRedeemRecordResponseDict
from .sapi_v1_blvt_redeem_response import SapiV1BlvtRedeemResponse, SapiV1BlvtRedeemResponseDict
from .sapi_v1_blvt_subscribe_record_response import (
    SapiV1BlvtSubscribeRecordResponse,
    SapiV1BlvtSubscribeRecordResponseDict,
)
from .sapi_v1_blvt_subscribe_response import SapiV1BlvtSubscribeResponse, SapiV1BlvtSubscribeResponseDict
from .sapi_v1_blvt_token_info_response import SapiV1BlvtTokenInfoResponse, SapiV1BlvtTokenInfoResponseDict
from .sapi_v1_blvt_user_limit_response import SapiV1BlvtUserLimitResponse, SapiV1BlvtUserLimitResponseDict
from .sapi_v1_c2_c_order_match_list_user_order_history_response import (
    SapiV1C2COrderMatchListUserOrderHistoryResponse,
    SapiV1C2COrderMatchListUserOrderHistoryResponseDict,
)
from .sapi_v1_capital_config_getall_response import (
    SapiV1CapitalConfigGetallResponse,
    SapiV1CapitalConfigGetallResponseDict,
)
from .sapi_v1_capital_contract_convertible_coins_response import (
    SapiV1CapitalContractConvertibleCoinsResponse,
    SapiV1CapitalContractConvertibleCoinsResponseDict,
)
from .sapi_v1_capital_deposit_address_list_response import (
    SapiV1CapitalDepositAddressListResponse,
    SapiV1CapitalDepositAddressListResponseDict,
)
from .sapi_v1_capital_deposit_address_response import (
    SapiV1CapitalDepositAddressResponse,
    SapiV1CapitalDepositAddressResponseDict,
)
from .sapi_v1_capital_deposit_credit_apply_response import (
    SapiV1CapitalDepositCreditApplyResponse,
    SapiV1CapitalDepositCreditApplyResponseDict,
)
from .sapi_v1_capital_deposit_hisrec_response import (
    SapiV1CapitalDepositHisrecResponse,
    SapiV1CapitalDepositHisrecResponseDict,
)
from .sapi_v1_capital_deposit_sub_address_response import (
    SapiV1CapitalDepositSubAddressResponse,
    SapiV1CapitalDepositSubAddressResponseDict,
)
from .sapi_v1_capital_deposit_sub_hisrec_response import (
    SapiV1CapitalDepositSubHisrecResponse,
    SapiV1CapitalDepositSubHisrecResponseDict,
)
from .sapi_v1_capital_withdraw_address_list_response import (
    SapiV1CapitalWithdrawAddressListResponse,
    SapiV1CapitalWithdrawAddressListResponseDict,
)
from .sapi_v1_capital_withdraw_apply_response import (
    SapiV1CapitalWithdrawApplyResponse,
    SapiV1CapitalWithdrawApplyResponseDict,
)
from .sapi_v1_capital_withdraw_history_response import (
    SapiV1CapitalWithdrawHistoryResponse,
    SapiV1CapitalWithdrawHistoryResponseDict,
)
from .sapi_v1_convert_accept_quote_response import (
    SapiV1ConvertAcceptQuoteResponse,
    SapiV1ConvertAcceptQuoteResponseDict,
)
from .sapi_v1_convert_asset_info_response import SapiV1ConvertAssetInfoResponse, SapiV1ConvertAssetInfoResponseDict
from .sapi_v1_convert_exchange_info_response import (
    SapiV1ConvertExchangeInfoResponse,
    SapiV1ConvertExchangeInfoResponseDict,
)
from .sapi_v1_convert_get_quote_response import SapiV1ConvertGetQuoteResponse, SapiV1ConvertGetQuoteResponseDict
from .sapi_v1_convert_limit_cancel_order_response import (
    SapiV1ConvertLimitCancelOrderResponse,
    SapiV1ConvertLimitCancelOrderResponseDict,
)
from .sapi_v1_convert_limit_place_order_response import (
    SapiV1ConvertLimitPlaceOrderResponse,
    SapiV1ConvertLimitPlaceOrderResponseDict,
)
from .sapi_v1_convert_limit_query_open_orders_response import (
    SapiV1ConvertLimitQueryOpenOrdersResponse,
    SapiV1ConvertLimitQueryOpenOrdersResponseDict,
)
from .sapi_v1_convert_order_status_response import (
    SapiV1ConvertOrderStatusResponse,
    SapiV1ConvertOrderStatusResponseDict,
)
from .sapi_v1_convert_trade_flow_response import SapiV1ConvertTradeFlowResponse, SapiV1ConvertTradeFlowResponseDict
from .sapi_v1_copy_trading_futures_lead_symbol_response import (
    SapiV1CopyTradingFuturesLeadSymbolResponse,
    SapiV1CopyTradingFuturesLeadSymbolResponseDict,
)
from .sapi_v1_copy_trading_futures_user_status_response import (
    SapiV1CopyTradingFuturesUserStatusResponse,
    SapiV1CopyTradingFuturesUserStatusResponseDict,
)
from .sapi_v1_dci_product_accounts_response import (
    SapiV1DciProductAccountsResponse,
    SapiV1DciProductAccountsResponseDict,
)
from .sapi_v1_dci_product_auto_compound_edit_status_response import (
    SapiV1DciProductAutoCompoundEditStatusResponse,
    SapiV1DciProductAutoCompoundEditStatusResponseDict,
)
from .sapi_v1_dci_product_list_response import SapiV1DciProductListResponse, SapiV1DciProductListResponseDict
from .sapi_v1_dci_product_positions_response import (
    SapiV1DciProductPositionsResponse,
    SapiV1DciProductPositionsResponseDict,
)
from .sapi_v1_dci_product_subscribe_response import (
    SapiV1DciProductSubscribeResponse,
    SapiV1DciProductSubscribeResponseDict,
)
from .sapi_v1_eth_staking_eth_history_rate_history_response import (
    SapiV1EthStakingEthHistoryRateHistoryResponse,
    SapiV1EthStakingEthHistoryRateHistoryResponseDict,
)
from .sapi_v1_eth_staking_eth_history_redemption_history_response import (
    SapiV1EthStakingEthHistoryRedemptionHistoryResponse,
    SapiV1EthStakingEthHistoryRedemptionHistoryResponseDict,
)
from .sapi_v1_eth_staking_eth_history_rewards_history_response import (
    SapiV1EthStakingEthHistoryRewardsHistoryResponse,
    SapiV1EthStakingEthHistoryRewardsHistoryResponseDict,
)
from .sapi_v1_eth_staking_eth_history_staking_history_response import (
    SapiV1EthStakingEthHistoryStakingHistoryResponse,
    SapiV1EthStakingEthHistoryStakingHistoryResponseDict,
)
from .sapi_v1_eth_staking_eth_history_wbeth_rewards_history_response import (
    SapiV1EthStakingEthHistoryWbethRewardsHistoryResponse,
    SapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict,
)
from .sapi_v1_eth_staking_eth_quota_response import (
    SapiV1EthStakingEthQuotaResponse,
    SapiV1EthStakingEthQuotaResponseDict,
)
from .sapi_v1_eth_staking_eth_redeem_response import (
    SapiV1EthStakingEthRedeemResponse,
    SapiV1EthStakingEthRedeemResponseDict,
)
from .sapi_v1_eth_staking_wbeth_history_unwrap_history_response import (
    SapiV1EthStakingWbethHistoryUnwrapHistoryResponse,
    SapiV1EthStakingWbethHistoryUnwrapHistoryResponseDict,
)
from .sapi_v1_eth_staking_wbeth_history_wrap_history_response import (
    SapiV1EthStakingWbethHistoryWrapHistoryResponse,
    SapiV1EthStakingWbethHistoryWrapHistoryResponseDict,
)
from .sapi_v1_eth_staking_wbeth_wrap_response import (
    SapiV1EthStakingWbethWrapResponse,
    SapiV1EthStakingWbethWrapResponseDict,
)
from .sapi_v1_fiat_orders_response import SapiV1FiatOrdersResponse, SapiV1FiatOrdersResponseDict
from .sapi_v1_fiat_payments_response import SapiV1FiatPaymentsResponse, SapiV1FiatPaymentsResponseDict
from .sapi_v1_futures_hist_data_link_response import (
    SapiV1FuturesHistDataLinkResponse,
    SapiV1FuturesHistDataLinkResponseDict,
)
from .sapi_v1_futures_transfer_response import SapiV1FuturesTransferResponse, SapiV1FuturesTransferResponseDict
from .sapi_v1_futures_transfer_response_get_future_account_transaction_history_list_user_data import (
    SapiV1FuturesTransferResponseGetFutureAccountTransactionHistoryListUserData,
    SapiV1FuturesTransferResponseGetFutureAccountTransactionHistoryListUserDataDict,
)
from .sapi_v1_giftcard_buy_code_response import SapiV1GiftcardBuyCodeResponse, SapiV1GiftcardBuyCodeResponseDict
from .sapi_v1_giftcard_buy_code_token_limit_response import (
    SapiV1GiftcardBuyCodeTokenLimitResponse,
    SapiV1GiftcardBuyCodeTokenLimitResponseDict,
)
from .sapi_v1_giftcard_create_code_response import (
    SapiV1GiftcardCreateCodeResponse,
    SapiV1GiftcardCreateCodeResponseDict,
)
from .sapi_v1_giftcard_cryptography_rsa_public_key_response import (
    SapiV1GiftcardCryptographyRsaPublicKeyResponse,
    SapiV1GiftcardCryptographyRsaPublicKeyResponseDict,
)
from .sapi_v1_giftcard_redeem_code_response import (
    SapiV1GiftcardRedeemCodeResponse,
    SapiV1GiftcardRedeemCodeResponseDict,
)
from .sapi_v1_giftcard_verify_response import SapiV1GiftcardVerifyResponse, SapiV1GiftcardVerifyResponseDict
from .sapi_v1_lending_auto_invest_all_asset_response import (
    SapiV1LendingAutoInvestAllAssetResponse,
    SapiV1LendingAutoInvestAllAssetResponseDict,
)
from .sapi_v1_lending_auto_invest_history_list_response import (
    SapiV1LendingAutoInvestHistoryListResponse,
    SapiV1LendingAutoInvestHistoryListResponseDict,
)
from .sapi_v1_lending_auto_invest_index_info_response import (
    SapiV1LendingAutoInvestIndexInfoResponse,
    SapiV1LendingAutoInvestIndexInfoResponseDict,
)
from .sapi_v1_lending_auto_invest_index_user_summary_response import (
    SapiV1LendingAutoInvestIndexUserSummaryResponse,
    SapiV1LendingAutoInvestIndexUserSummaryResponseDict,
)
from .sapi_v1_lending_auto_invest_one_off_response import (
    SapiV1LendingAutoInvestOneOffResponse,
    SapiV1LendingAutoInvestOneOffResponseDict,
)
from .sapi_v1_lending_auto_invest_one_off_status_response import (
    SapiV1LendingAutoInvestOneOffStatusResponse,
    SapiV1LendingAutoInvestOneOffStatusResponseDict,
)
from .sapi_v1_lending_auto_invest_plan_add_response import (
    SapiV1LendingAutoInvestPlanAddResponse,
    SapiV1LendingAutoInvestPlanAddResponseDict,
)
from .sapi_v1_lending_auto_invest_plan_edit_response import (
    SapiV1LendingAutoInvestPlanEditResponse,
    SapiV1LendingAutoInvestPlanEditResponseDict,
)
from .sapi_v1_lending_auto_invest_plan_edit_status_response import (
    SapiV1LendingAutoInvestPlanEditStatusResponse,
    SapiV1LendingAutoInvestPlanEditStatusResponseDict,
)
from .sapi_v1_lending_auto_invest_plan_id_response import (
    SapiV1LendingAutoInvestPlanIdResponse,
    SapiV1LendingAutoInvestPlanIdResponseDict,
)
from .sapi_v1_lending_auto_invest_plan_list_response import (
    SapiV1LendingAutoInvestPlanListResponse,
    SapiV1LendingAutoInvestPlanListResponseDict,
)
from .sapi_v1_lending_auto_invest_rebalance_history_response import (
    SapiV1LendingAutoInvestRebalanceHistoryResponse,
    SapiV1LendingAutoInvestRebalanceHistoryResponseDict,
)
from .sapi_v1_lending_auto_invest_redeem_history_response import (
    SapiV1LendingAutoInvestRedeemHistoryResponse,
    SapiV1LendingAutoInvestRedeemHistoryResponseDict,
)
from .sapi_v1_lending_auto_invest_redeem_response import (
    SapiV1LendingAutoInvestRedeemResponse,
    SapiV1LendingAutoInvestRedeemResponseDict,
)
from .sapi_v1_lending_auto_invest_source_asset_list_response import (
    SapiV1LendingAutoInvestSourceAssetListResponse,
    SapiV1LendingAutoInvestSourceAssetListResponseDict,
)
from .sapi_v1_lending_auto_invest_target_asset_list_response import (
    SapiV1LendingAutoInvestTargetAssetListResponse,
    SapiV1LendingAutoInvestTargetAssetListResponseDict,
)
from .sapi_v1_lending_auto_invest_target_asset_roi_list_response import (
    SapiV1LendingAutoInvestTargetAssetRoiListResponse,
    SapiV1LendingAutoInvestTargetAssetRoiListResponseDict,
)
from .sapi_v1_lending_customized_fixed_purchase_response import (
    SapiV1LendingCustomizedFixedPurchaseResponse,
    SapiV1LendingCustomizedFixedPurchaseResponseDict,
)
from .sapi_v1_lending_position_changed_response import (
    SapiV1LendingPositionChangedResponse,
    SapiV1LendingPositionChangedResponseDict,
)
from .sapi_v1_lending_project_list_response import (
    SapiV1LendingProjectListResponse,
    SapiV1LendingProjectListResponseDict,
)
from .sapi_v1_lending_project_position_list_response import (
    SapiV1LendingProjectPositionListResponse,
    SapiV1LendingProjectPositionListResponseDict,
)
from .sapi_v1_loan_adjust_ltv_response import SapiV1LoanAdjustLtvResponse, SapiV1LoanAdjustLtvResponseDict
from .sapi_v1_loan_borrow_history_response import SapiV1LoanBorrowHistoryResponse, SapiV1LoanBorrowHistoryResponseDict
from .sapi_v1_loan_borrow_response import SapiV1LoanBorrowResponse, SapiV1LoanBorrowResponseDict
from .sapi_v1_loan_collateral_data_response import (
    SapiV1LoanCollateralDataResponse,
    SapiV1LoanCollateralDataResponseDict,
)
from .sapi_v1_loan_customize_margin_call_response import (
    SapiV1LoanCustomizeMarginCallResponse,
    SapiV1LoanCustomizeMarginCallResponseDict,
)
from .sapi_v1_loan_income_response import SapiV1LoanIncomeResponse, SapiV1LoanIncomeResponseDict
from .sapi_v1_loan_loanable_data_response import SapiV1LoanLoanableDataResponse, SapiV1LoanLoanableDataResponseDict
from .sapi_v1_loan_ltv_adjustment_history_response import (
    SapiV1LoanLtvAdjustmentHistoryResponse,
    SapiV1LoanLtvAdjustmentHistoryResponseDict,
)
from .sapi_v1_loan_ongoing_orders_response import SapiV1LoanOngoingOrdersResponse, SapiV1LoanOngoingOrdersResponseDict
from .sapi_v1_loan_repay_collateral_rate_response import (
    SapiV1LoanRepayCollateralRateResponse,
    SapiV1LoanRepayCollateralRateResponseDict,
)
from .sapi_v1_loan_repay_history_response import SapiV1LoanRepayHistoryResponse, SapiV1LoanRepayHistoryResponseDict
from .sapi_v1_loan_vip_borrow_response import SapiV1LoanVipBorrowResponse, SapiV1LoanVipBorrowResponseDict
from .sapi_v1_loan_vip_collateral_account_response import (
    SapiV1LoanVipCollateralAccountResponse,
    SapiV1LoanVipCollateralAccountResponseDict,
)
from .sapi_v1_loan_vip_collateral_data_response import (
    SapiV1LoanVipCollateralDataResponse,
    SapiV1LoanVipCollateralDataResponseDict,
)
from .sapi_v1_loan_vip_loanable_data_response import (
    SapiV1LoanVipLoanableDataResponse,
    SapiV1LoanVipLoanableDataResponseDict,
)
from .sapi_v1_loan_vip_ongoing_orders_response import (
    SapiV1LoanVipOngoingOrdersResponse,
    SapiV1LoanVipOngoingOrdersResponseDict,
)
from .sapi_v1_loan_vip_renew_response import SapiV1LoanVipRenewResponse, SapiV1LoanVipRenewResponseDict
from .sapi_v1_loan_vip_repay_history_response import (
    SapiV1LoanVipRepayHistoryResponse,
    SapiV1LoanVipRepayHistoryResponseDict,
)
from .sapi_v1_loan_vip_repay_response import SapiV1LoanVipRepayResponse, SapiV1LoanVipRepayResponseDict
from .sapi_v1_loan_vip_request_data_response import (
    SapiV1LoanVipRequestDataResponse,
    SapiV1LoanVipRequestDataResponseDict,
)
from .sapi_v1_loan_vip_request_interest_rate_response import (
    SapiV1LoanVipRequestInterestRateResponse,
    SapiV1LoanVipRequestInterestRateResponseDict,
)
from .sapi_v1_managed_subaccount_account_snapshot_response import (
    SapiV1ManagedSubaccountAccountSnapshotResponse,
    SapiV1ManagedSubaccountAccountSnapshotResponseDict,
)
from .sapi_v1_managed_subaccount_asset_response import (
    SapiV1ManagedSubaccountAssetResponse,
    SapiV1ManagedSubaccountAssetResponseDict,
)
from .sapi_v1_managed_subaccount_deposit_address_response import (
    SapiV1ManagedSubaccountDepositAddressResponse,
    SapiV1ManagedSubaccountDepositAddressResponseDict,
)
from .sapi_v1_managed_subaccount_deposit_response import (
    SapiV1ManagedSubaccountDepositResponse,
    SapiV1ManagedSubaccountDepositResponseDict,
)
from .sapi_v1_managed_subaccount_fetch_future_asset_response import (
    SapiV1ManagedSubaccountFetchFutureAssetResponse,
    SapiV1ManagedSubaccountFetchFutureAssetResponseDict,
)
from .sapi_v1_managed_subaccount_info_response import (
    SapiV1ManagedSubaccountInfoResponse,
    SapiV1ManagedSubaccountInfoResponseDict,
)
from .sapi_v1_managed_subaccount_margin_asset_response import (
    SapiV1ManagedSubaccountMarginAssetResponse,
    SapiV1ManagedSubaccountMarginAssetResponseDict,
)
from .sapi_v1_managed_subaccount_query_trans_log_for_investor_response import (
    SapiV1ManagedSubaccountQueryTransLogForInvestorResponse,
    SapiV1ManagedSubaccountQueryTransLogForInvestorResponseDict,
)
from .sapi_v1_managed_subaccount_query_trans_log_for_trade_parent_response import (
    SapiV1ManagedSubaccountQueryTransLogForTradeParentResponse,
    SapiV1ManagedSubaccountQueryTransLogForTradeParentResponseDict,
)
from .sapi_v1_managed_subaccount_query_trans_log_response import (
    SapiV1ManagedSubaccountQueryTransLogResponse,
    SapiV1ManagedSubaccountQueryTransLogResponseDict,
)
from .sapi_v1_managed_subaccount_withdraw_response import (
    SapiV1ManagedSubaccountWithdrawResponse,
    SapiV1ManagedSubaccountWithdrawResponseDict,
)
from .sapi_v1_margin_account_response import SapiV1MarginAccountResponse, SapiV1MarginAccountResponseDict
from .sapi_v1_margin_all_assets_response import SapiV1MarginAllAssetsResponse, SapiV1MarginAllAssetsResponseDict
from .sapi_v1_margin_all_order_list_response import (
    SapiV1MarginAllOrderListResponse,
    SapiV1MarginAllOrderListResponseDict,
)
from .sapi_v1_margin_all_pairs_response import SapiV1MarginAllPairsResponse, SapiV1MarginAllPairsResponseDict
from .sapi_v1_margin_available_inventory_response import (
    SapiV1MarginAvailableInventoryResponse,
    SapiV1MarginAvailableInventoryResponseDict,
)
from .sapi_v1_margin_borrow_repay_response import SapiV1MarginBorrowRepayResponse, SapiV1MarginBorrowRepayResponseDict
from .sapi_v1_margin_borrow_repay_response_query_borrow_repay_records_in_margin_account_user_data import (
    SapiV1MarginBorrowRepayResponseQueryBorrowRepayRecordsInMarginAccountUserData,
    SapiV1MarginBorrowRepayResponseQueryBorrowRepayRecordsInMarginAccountUserDataDict,
)
from .sapi_v1_margin_capital_flow_response import SapiV1MarginCapitalFlowResponse, SapiV1MarginCapitalFlowResponseDict
from .sapi_v1_margin_cross_margin_collateral_ratio_response import (
    SapiV1MarginCrossMarginCollateralRatioResponse,
    SapiV1MarginCrossMarginCollateralRatioResponseDict,
)
from .sapi_v1_margin_cross_margin_data_response import (
    SapiV1MarginCrossMarginDataResponse,
    SapiV1MarginCrossMarginDataResponseDict,
)
from .sapi_v1_margin_delist_schedule_response import (
    SapiV1MarginDelistScheduleResponse,
    SapiV1MarginDelistScheduleResponseDict,
)
from .sapi_v1_margin_exchange_small_liability_history_response import (
    SapiV1MarginExchangeSmallLiabilityHistoryResponse,
    SapiV1MarginExchangeSmallLiabilityHistoryResponseDict,
)
from .sapi_v1_margin_exchange_small_liability_response import (
    SapiV1MarginExchangeSmallLiabilityResponse,
    SapiV1MarginExchangeSmallLiabilityResponseDict,
)
from .sapi_v1_margin_force_liquidation_rec_response import (
    SapiV1MarginForceLiquidationRecResponse,
    SapiV1MarginForceLiquidationRecResponseDict,
)
from .sapi_v1_margin_interest_history_response import (
    SapiV1MarginInterestHistoryResponse,
    SapiV1MarginInterestHistoryResponseDict,
)
from .sapi_v1_margin_interest_rate_history_response import (
    SapiV1MarginInterestRateHistoryResponse,
    SapiV1MarginInterestRateHistoryResponseDict,
)
from .sapi_v1_margin_isolated_account_limit_response import (
    SapiV1MarginIsolatedAccountLimitResponse,
    SapiV1MarginIsolatedAccountLimitResponseDict,
)
from .sapi_v1_margin_isolated_account_response import (
    SapiV1MarginIsolatedAccountResponse,
    SapiV1MarginIsolatedAccountResponseDict,
)
from .sapi_v1_margin_isolated_all_pairs_response import (
    SapiV1MarginIsolatedAllPairsResponse,
    SapiV1MarginIsolatedAllPairsResponseDict,
)
from .sapi_v1_margin_isolated_margin_data_response import (
    SapiV1MarginIsolatedMarginDataResponse,
    SapiV1MarginIsolatedMarginDataResponseDict,
)
from .sapi_v1_margin_isolated_margin_tier_response import (
    SapiV1MarginIsolatedMarginTierResponse,
    SapiV1MarginIsolatedMarginTierResponseDict,
)
from .sapi_v1_margin_leverage_bracket_response import (
    SapiV1MarginLeverageBracketResponse,
    SapiV1MarginLeverageBracketResponseDict,
)
from .sapi_v1_margin_manual_liquidation_response import (
    SapiV1MarginManualLiquidationResponse,
    SapiV1MarginManualLiquidationResponseDict,
)
from .sapi_v1_margin_max_borrowable_response import (
    SapiV1MarginMaxBorrowableResponse,
    SapiV1MarginMaxBorrowableResponseDict,
)
from .sapi_v1_margin_max_leverage_response import SapiV1MarginMaxLeverageResponse, SapiV1MarginMaxLeverageResponseDict
from .sapi_v1_margin_max_transferable_response import (
    SapiV1MarginMaxTransferableResponse,
    SapiV1MarginMaxTransferableResponseDict,
)
from .sapi_v1_margin_next_hourly_interest_rate_response import (
    SapiV1MarginNextHourlyInterestRateResponse,
    SapiV1MarginNextHourlyInterestRateResponseDict,
)
from .sapi_v1_margin_open_order_list_response import (
    SapiV1MarginOpenOrderListResponse,
    SapiV1MarginOpenOrderListResponseDict,
)
from .sapi_v1_margin_order_list_response import SapiV1MarginOrderListResponse, SapiV1MarginOrderListResponseDict
from .sapi_v1_margin_order_oco_response import SapiV1MarginOrderOcoResponse, SapiV1MarginOrderOcoResponseDict
from .sapi_v1_margin_order_oto_response import SapiV1MarginOrderOtoResponse, SapiV1MarginOrderOtoResponseDict
from .sapi_v1_margin_order_otoco_response import SapiV1MarginOrderOtocoResponse, SapiV1MarginOrderOtocoResponseDict
from .sapi_v1_margin_price_index_response import SapiV1MarginPriceIndexResponse, SapiV1MarginPriceIndexResponseDict
from .sapi_v1_margin_rate_limit_order_response import (
    SapiV1MarginRateLimitOrderResponse,
    SapiV1MarginRateLimitOrderResponseDict,
)
from .sapi_v1_margin_trade_coeff_response import SapiV1MarginTradeCoeffResponse, SapiV1MarginTradeCoeffResponseDict
from .sapi_v1_margin_transfer_response import SapiV1MarginTransferResponse, SapiV1MarginTransferResponseDict
from .sapi_v1_mining_hash_transfer_config_cancel_response import (
    SapiV1MiningHashTransferConfigCancelResponse,
    SapiV1MiningHashTransferConfigCancelResponseDict,
)
from .sapi_v1_mining_hash_transfer_config_details_list_response import (
    SapiV1MiningHashTransferConfigDetailsListResponse,
    SapiV1MiningHashTransferConfigDetailsListResponseDict,
)
from .sapi_v1_mining_hash_transfer_config_response import (
    SapiV1MiningHashTransferConfigResponse,
    SapiV1MiningHashTransferConfigResponseDict,
)
from .sapi_v1_mining_hash_transfer_profit_details_response import (
    SapiV1MiningHashTransferProfitDetailsResponse,
    SapiV1MiningHashTransferProfitDetailsResponseDict,
)
from .sapi_v1_mining_payment_list_response import SapiV1MiningPaymentListResponse, SapiV1MiningPaymentListResponseDict
from .sapi_v1_mining_payment_other_response import (
    SapiV1MiningPaymentOtherResponse,
    SapiV1MiningPaymentOtherResponseDict,
)
from .sapi_v1_mining_payment_uid_response import SapiV1MiningPaymentUidResponse, SapiV1MiningPaymentUidResponseDict
from .sapi_v1_mining_pub_algo_list_response import SapiV1MiningPubAlgoListResponse, SapiV1MiningPubAlgoListResponseDict
from .sapi_v1_mining_pub_coin_list_response import SapiV1MiningPubCoinListResponse, SapiV1MiningPubCoinListResponseDict
from .sapi_v1_mining_statistics_user_list_response import (
    SapiV1MiningStatisticsUserListResponse,
    SapiV1MiningStatisticsUserListResponseDict,
)
from .sapi_v1_mining_statistics_user_status_response import (
    SapiV1MiningStatisticsUserStatusResponse,
    SapiV1MiningStatisticsUserStatusResponseDict,
)
from .sapi_v1_mining_worker_detail_response import (
    SapiV1MiningWorkerDetailResponse,
    SapiV1MiningWorkerDetailResponseDict,
)
from .sapi_v1_mining_worker_list_response import SapiV1MiningWorkerListResponse, SapiV1MiningWorkerListResponseDict
from .sapi_v1_nft_history_deposit_response import SapiV1NftHistoryDepositResponse, SapiV1NftHistoryDepositResponseDict
from .sapi_v1_nft_history_transactions_response import (
    SapiV1NftHistoryTransactionsResponse,
    SapiV1NftHistoryTransactionsResponseDict,
)
from .sapi_v1_nft_history_withdraw_response import (
    SapiV1NftHistoryWithdrawResponse,
    SapiV1NftHistoryWithdrawResponseDict,
)
from .sapi_v1_nft_user_get_asset_response import SapiV1NftUserGetAssetResponse, SapiV1NftUserGetAssetResponseDict
from .sapi_v1_pay_transactions_response import SapiV1PayTransactionsResponse, SapiV1PayTransactionsResponseDict
from .sapi_v1_portfolio_account_response import SapiV1PortfolioAccountResponse, SapiV1PortfolioAccountResponseDict
from .sapi_v1_portfolio_asset_collection_response import (
    SapiV1PortfolioAssetCollectionResponse,
    SapiV1PortfolioAssetCollectionResponseDict,
)
from .sapi_v1_portfolio_asset_index_price_response import (
    SapiV1PortfolioAssetIndexPriceResponse,
    SapiV1PortfolioAssetIndexPriceResponseDict,
)
from .sapi_v1_portfolio_auto_collection_response import (
    SapiV1PortfolioAutoCollectionResponse,
    SapiV1PortfolioAutoCollectionResponseDict,
)
from .sapi_v1_portfolio_bnb_transfer_response import (
    SapiV1PortfolioBnbTransferResponse,
    SapiV1PortfolioBnbTransferResponseDict,
)
from .sapi_v1_portfolio_collateral_rate_response import (
    SapiV1PortfolioCollateralRateResponse,
    SapiV1PortfolioCollateralRateResponseDict,
)
from .sapi_v1_portfolio_interest_history_response import (
    SapiV1PortfolioInterestHistoryResponse,
    SapiV1PortfolioInterestHistoryResponseDict,
)
from .sapi_v1_portfolio_margin_asset_leverage_response import (
    SapiV1PortfolioMarginAssetLeverageResponse,
    SapiV1PortfolioMarginAssetLeverageResponseDict,
)
from .sapi_v1_portfolio_pm_loan_response import SapiV1PortfolioPmLoanResponse, SapiV1PortfolioPmLoanResponseDict
from .sapi_v1_portfolio_repay_futures_negative_balance_response import (
    SapiV1PortfolioRepayFuturesNegativeBalanceResponse,
    SapiV1PortfolioRepayFuturesNegativeBalanceResponseDict,
)
from .sapi_v1_portfolio_repay_futures_switch_response import (
    SapiV1PortfolioRepayFuturesSwitchResponse,
    SapiV1PortfolioRepayFuturesSwitchResponseDict,
)
from .sapi_v1_portfolio_repay_futures_switch_response_get_auto_repay_futures_status_user_data import (
    SapiV1PortfolioRepayFuturesSwitchResponseGetAutoRepayFuturesStatusUserData,
    SapiV1PortfolioRepayFuturesSwitchResponseGetAutoRepayFuturesStatusUserDataDict,
)
from .sapi_v1_portfolio_repay_response import SapiV1PortfolioRepayResponse, SapiV1PortfolioRepayResponseDict
from .sapi_v1_rebate_tax_query_response import SapiV1RebateTaxQueryResponse, SapiV1RebateTaxQueryResponseDict
from .sapi_v1_simple_earn_account_response import SapiV1SimpleEarnAccountResponse, SapiV1SimpleEarnAccountResponseDict
from .sapi_v1_simple_earn_flexible_history_collateral_record_response import (
    SapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse,
    SapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict,
)
from .sapi_v1_simple_earn_flexible_history_rate_history_response import (
    SapiV1SimpleEarnFlexibleHistoryRateHistoryResponse,
    SapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict,
)
from .sapi_v1_simple_earn_flexible_history_redemption_record_response import (
    SapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse,
    SapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict,
)
from .sapi_v1_simple_earn_flexible_history_rewards_record_response import (
    SapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse,
    SapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict,
)
from .sapi_v1_simple_earn_flexible_history_subscription_record_response import (
    SapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse,
    SapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict,
)
from .sapi_v1_simple_earn_flexible_list_response import (
    SapiV1SimpleEarnFlexibleListResponse,
    SapiV1SimpleEarnFlexibleListResponseDict,
)
from .sapi_v1_simple_earn_flexible_personal_left_quota_response import (
    SapiV1SimpleEarnFlexiblePersonalLeftQuotaResponse,
    SapiV1SimpleEarnFlexiblePersonalLeftQuotaResponseDict,
)
from .sapi_v1_simple_earn_flexible_position_response import (
    SapiV1SimpleEarnFlexiblePositionResponse,
    SapiV1SimpleEarnFlexiblePositionResponseDict,
)
from .sapi_v1_simple_earn_flexible_redeem_response import (
    SapiV1SimpleEarnFlexibleRedeemResponse,
    SapiV1SimpleEarnFlexibleRedeemResponseDict,
)
from .sapi_v1_simple_earn_flexible_set_auto_subscribe_response import (
    SapiV1SimpleEarnFlexibleSetAutoSubscribeResponse,
    SapiV1SimpleEarnFlexibleSetAutoSubscribeResponseDict,
)
from .sapi_v1_simple_earn_flexible_subscribe_response import (
    SapiV1SimpleEarnFlexibleSubscribeResponse,
    SapiV1SimpleEarnFlexibleSubscribeResponseDict,
)
from .sapi_v1_simple_earn_flexible_subscription_preview_response import (
    SapiV1SimpleEarnFlexibleSubscriptionPreviewResponse,
    SapiV1SimpleEarnFlexibleSubscriptionPreviewResponseDict,
)
from .sapi_v1_simple_earn_locked_history_redemption_record_response import (
    SapiV1SimpleEarnLockedHistoryRedemptionRecordResponse,
    SapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict,
)
from .sapi_v1_simple_earn_locked_history_rewards_record_response import (
    SapiV1SimpleEarnLockedHistoryRewardsRecordResponse,
    SapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict,
)
from .sapi_v1_simple_earn_locked_history_subscription_record_response import (
    SapiV1SimpleEarnLockedHistorySubscriptionRecordResponse,
    SapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict,
)
from .sapi_v1_simple_earn_locked_list_response import (
    SapiV1SimpleEarnLockedListResponse,
    SapiV1SimpleEarnLockedListResponseDict,
)
from .sapi_v1_simple_earn_locked_personal_left_quota_response import (
    SapiV1SimpleEarnLockedPersonalLeftQuotaResponse,
    SapiV1SimpleEarnLockedPersonalLeftQuotaResponseDict,
)
from .sapi_v1_simple_earn_locked_position_response import (
    SapiV1SimpleEarnLockedPositionResponse,
    SapiV1SimpleEarnLockedPositionResponseDict,
)
from .sapi_v1_simple_earn_locked_redeem_response import (
    SapiV1SimpleEarnLockedRedeemResponse,
    SapiV1SimpleEarnLockedRedeemResponseDict,
)
from .sapi_v1_simple_earn_locked_set_auto_subscribe_response import (
    SapiV1SimpleEarnLockedSetAutoSubscribeResponse,
    SapiV1SimpleEarnLockedSetAutoSubscribeResponseDict,
)
from .sapi_v1_simple_earn_locked_set_redeem_option_response import (
    SapiV1SimpleEarnLockedSetRedeemOptionResponse,
    SapiV1SimpleEarnLockedSetRedeemOptionResponseDict,
)
from .sapi_v1_simple_earn_locked_subscribe_response import (
    SapiV1SimpleEarnLockedSubscribeResponse,
    SapiV1SimpleEarnLockedSubscribeResponseDict,
)
from .sapi_v1_simple_earn_locked_subscription_preview_response import (
    SapiV1SimpleEarnLockedSubscriptionPreviewResponse,
    SapiV1SimpleEarnLockedSubscriptionPreviewResponseDict,
)
from .sapi_v1_spot_delist_schedule_response import (
    SapiV1SpotDelistScheduleResponse,
    SapiV1SpotDelistScheduleResponseDict,
)
from .sapi_v1_sub_account_blvt_enable_response import (
    SapiV1SubAccountBlvtEnableResponse,
    SapiV1SubAccountBlvtEnableResponseDict,
)
from .sapi_v1_sub_account_eoptions_enable_response import (
    SapiV1SubAccountEoptionsEnableResponse,
    SapiV1SubAccountEoptionsEnableResponseDict,
)
from .sapi_v1_sub_account_futures_account_response import (
    SapiV1SubAccountFuturesAccountResponse,
    SapiV1SubAccountFuturesAccountResponseDict,
)
from .sapi_v1_sub_account_futures_account_summary_response import (
    SapiV1SubAccountFuturesAccountSummaryResponse,
    SapiV1SubAccountFuturesAccountSummaryResponseDict,
)
from .sapi_v1_sub_account_futures_enable_response import (
    SapiV1SubAccountFuturesEnableResponse,
    SapiV1SubAccountFuturesEnableResponseDict,
)
from .sapi_v1_sub_account_futures_internal_transfer_response import (
    SapiV1SubAccountFuturesInternalTransferResponse,
    SapiV1SubAccountFuturesInternalTransferResponseDict,
)
from .sapi_v1_sub_account_futures_internal_transfer_response_variant_vfyznh import (
    SapiV1SubAccountFuturesInternalTransferResponseVariantVfyznh,
    SapiV1SubAccountFuturesInternalTransferResponseVariantVfyznhDict,
)
from .sapi_v1_sub_account_futures_position_risk_response import (
    SapiV1SubAccountFuturesPositionRiskResponse,
    SapiV1SubAccountFuturesPositionRiskResponseDict,
)
from .sapi_v1_sub_account_futures_transfer_response import (
    SapiV1SubAccountFuturesTransferResponse,
    SapiV1SubAccountFuturesTransferResponseDict,
)
from .sapi_v1_sub_account_list_response import SapiV1SubAccountListResponse, SapiV1SubAccountListResponseDict
from .sapi_v1_sub_account_margin_account_response import (
    SapiV1SubAccountMarginAccountResponse,
    SapiV1SubAccountMarginAccountResponseDict,
)
from .sapi_v1_sub_account_margin_account_summary_response import (
    SapiV1SubAccountMarginAccountSummaryResponse,
    SapiV1SubAccountMarginAccountSummaryResponseDict,
)
from .sapi_v1_sub_account_margin_enable_response import (
    SapiV1SubAccountMarginEnableResponse,
    SapiV1SubAccountMarginEnableResponseDict,
)
from .sapi_v1_sub_account_margin_transfer_response import (
    SapiV1SubAccountMarginTransferResponse,
    SapiV1SubAccountMarginTransferResponseDict,
)
from .sapi_v1_sub_account_spot_summary_response import (
    SapiV1SubAccountSpotSummaryResponse,
    SapiV1SubAccountSpotSummaryResponseDict,
)
from .sapi_v1_sub_account_status_response import SapiV1SubAccountStatusResponse, SapiV1SubAccountStatusResponseDict
from .sapi_v1_sub_account_sub_account_api_ip_restriction_ip_list_response import (
    SapiV1SubAccountSubAccountApiIpRestrictionIpListResponse,
    SapiV1SubAccountSubAccountApiIpRestrictionIpListResponseDict,
)
from .sapi_v1_sub_account_sub_account_api_ip_restriction_response import (
    SapiV1SubAccountSubAccountApiIpRestrictionResponse,
    SapiV1SubAccountSubAccountApiIpRestrictionResponseDict,
)
from .sapi_v1_sub_account_sub_transfer_history_response import (
    SapiV1SubAccountSubTransferHistoryResponse,
    SapiV1SubAccountSubTransferHistoryResponseDict,
)
from .sapi_v1_sub_account_transaction_statistics_response import (
    SapiV1SubAccountTransactionStatisticsResponse,
    SapiV1SubAccountTransactionStatisticsResponseDict,
)
from .sapi_v1_sub_account_transfer_sub_to_master_response import (
    SapiV1SubAccountTransferSubToMasterResponse,
    SapiV1SubAccountTransferSubToMasterResponseDict,
)
from .sapi_v1_sub_account_transfer_sub_to_sub_response import (
    SapiV1SubAccountTransferSubToSubResponse,
    SapiV1SubAccountTransferSubToSubResponseDict,
)
from .sapi_v1_sub_account_transfer_sub_user_history_response import (
    SapiV1SubAccountTransferSubUserHistoryResponse,
    SapiV1SubAccountTransferSubUserHistoryResponseDict,
)
from .sapi_v1_sub_account_universal_transfer_response import (
    SapiV1SubAccountUniversalTransferResponse,
    SapiV1SubAccountUniversalTransferResponseDict,
)
from .sapi_v1_sub_account_universal_transfer_response_universal_transfer_for_master_account import (
    SapiV1SubAccountUniversalTransferResponseUniversalTransferForMasterAccount,
    SapiV1SubAccountUniversalTransferResponseUniversalTransferForMasterAccountDict,
)
from .sapi_v1_sub_account_virtual_sub_account_response import (
    SapiV1SubAccountVirtualSubAccountResponse,
    SapiV1SubAccountVirtualSubAccountResponseDict,
)
from .sapi_v1_system_status_response import SapiV1SystemStatusResponse, SapiV1SystemStatusResponseDict
from .sapi_v1_user_data_stream_isolated_response import (
    SapiV1UserDataStreamIsolatedResponse,
    SapiV1UserDataStreamIsolatedResponseDict,
)
from .sapi_v1_user_data_stream_response import SapiV1UserDataStreamResponse, SapiV1UserDataStreamResponseDict
from .sapi_v2_eth_staking_account_response import SapiV2EthStakingAccountResponse, SapiV2EthStakingAccountResponseDict
from .sapi_v2_eth_staking_eth_stake_response import (
    SapiV2EthStakingEthStakeResponse,
    SapiV2EthStakingEthStakeResponseDict,
)
from .sapi_v2_loan_flexible_adjust_ltv_response import (
    SapiV2LoanFlexibleAdjustLtvResponse,
    SapiV2LoanFlexibleAdjustLtvResponseDict,
)
from .sapi_v2_loan_flexible_borrow_history_response import (
    SapiV2LoanFlexibleBorrowHistoryResponse,
    SapiV2LoanFlexibleBorrowHistoryResponseDict,
)
from .sapi_v2_loan_flexible_borrow_response import (
    SapiV2LoanFlexibleBorrowResponse,
    SapiV2LoanFlexibleBorrowResponseDict,
)
from .sapi_v2_loan_flexible_collateral_data_response import (
    SapiV2LoanFlexibleCollateralDataResponse,
    SapiV2LoanFlexibleCollateralDataResponseDict,
)
from .sapi_v2_loan_flexible_loanable_data_response import (
    SapiV2LoanFlexibleLoanableDataResponse,
    SapiV2LoanFlexibleLoanableDataResponseDict,
)
from .sapi_v2_loan_flexible_ltv_adjustment_history_response import (
    SapiV2LoanFlexibleLtvAdjustmentHistoryResponse,
    SapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict,
)
from .sapi_v2_loan_flexible_ongoing_orders_response import (
    SapiV2LoanFlexibleOngoingOrdersResponse,
    SapiV2LoanFlexibleOngoingOrdersResponseDict,
)
from .sapi_v2_loan_flexible_repay_history_response import (
    SapiV2LoanFlexibleRepayHistoryResponse,
    SapiV2LoanFlexibleRepayHistoryResponseDict,
)
from .sapi_v2_loan_flexible_repay_response import SapiV2LoanFlexibleRepayResponse, SapiV2LoanFlexibleRepayResponseDict
from .sapi_v2_portfolio_collateral_rate_response import (
    SapiV2PortfolioCollateralRateResponse,
    SapiV2PortfolioCollateralRateResponseDict,
)
from .sapi_v2_sub_account_sub_account_api_ip_restriction_response import (
    SapiV2SubAccountSubAccountApiIpRestrictionResponse,
    SapiV2SubAccountSubAccountApiIpRestrictionResponseDict,
)
from .sapi_v3_asset_get_user_asset_response import SapiV3AssetGetUserAssetResponse, SapiV3AssetGetUserAssetResponseDict
from .sapi_v3_sub_account_assets_response import SapiV3SubAccountAssetsResponse, SapiV3SubAccountAssetsResponseDict
from .sapi_v4_sub_account_assets_response import SapiV4SubAccountAssetsResponse, SapiV4SubAccountAssetsResponseDict
from .snapshot_futures import SnapshotFutures, SnapshotFuturesDict
from .snapshot_margin import SnapshotMargin, SnapshotMarginDict
from .snapshot_spot import SnapshotSpot, SnapshotSpotDict
from .snapshot_vo import SnapshotVo, SnapshotVoDict
from .snapshot_vo_sapi_v1_managed_subaccount_fetch_future_asset_response import (
    SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse,
    SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict,
)
from .snapshot_vo_snapshot_futures import SnapshotVoSnapshotFutures, SnapshotVoSnapshotFuturesDict
from .snapshot_vo_snapshot_margin import SnapshotVoSnapshotMargin, SnapshotVoSnapshotMarginDict
from .source_asset import SourceAsset, SourceAssetDict
from .spot_sub_user_asset_btc_vo_list import SpotSubUserAssetBtcVoList, SpotSubUserAssetBtcVoListDict
from .standard_commission import StandardCommission, StandardCommissionDict
from .sub_account import SubAccount, SubAccountDict
from .sub_account_coin_futures_details import SubAccountCoinFuturesDetails, SubAccountCoinFuturesDetailsDict
from .sub_account_coin_futures_position_risk import (
    SubAccountCoinFuturesPositionRisk,
    SubAccountCoinFuturesPositionRiskDict,
)
from .sub_account_coin_futures_summary import SubAccountCoinFuturesSummary, SubAccountCoinFuturesSummaryDict
from .sub_account_list import SubAccountList, SubAccountListDict
from .sub_account_list_delivery_account_summary_resp import (
    SubAccountListDeliveryAccountSummaryResp,
    SubAccountListDeliveryAccountSummaryRespDict,
)
from .sub_account_list_sapi_v1_sub_account_futures_account_summary_response import (
    SubAccountListSapiV1SubAccountFuturesAccountSummaryResponse,
    SubAccountListSapiV1SubAccountFuturesAccountSummaryResponseDict,
)
from .sub_account_list_sapi_v1_sub_account_margin_account_summary_response import (
    SubAccountListSapiV1SubAccountMarginAccountSummaryResponse,
    SubAccountListSapiV1SubAccountMarginAccountSummaryResponseDict,
)
from .sub_account_usdt_futures_details import SubAccountUsdtFuturesDetails, SubAccountUsdtFuturesDetailsDict
from .sub_account_usdt_futures_position_risk import (
    SubAccountUsdtFuturesPositionRisk,
    SubAccountUsdtFuturesPositionRiskDict,
)
from .sub_account_usdt_futures_summary import SubAccountUsdtFuturesSummary, SubAccountUsdtFuturesSummaryDict
from .sub_order import SubOrder, SubOrderDict
from .sub_order_sapi_v1_algo_spot_sub_orders_response import (
    SubOrderSapiV1AlgoSpotSubOrdersResponse,
    SubOrderSapiV1AlgoSpotSubOrdersResponseDict,
)
from .symbol import Symbol, SymbolDict
from .tax_commission import TaxCommission, TaxCommissionDict
from .ticker import Ticker, TickerDict
from .tier_annual_percentage_rate import TierAnnualPercentageRate, TierAnnualPercentageRateDict
from .token import Token, TokenDict
from .trade import Trade, TradeDict
from .trade_info_vo import TradeInfoVo, TradeInfoVoDict
from .transaction import Transaction, TransactionDict
from .transaction_detail import TransactionDetail, TransactionDetailDict
from .transfer import Transfer, TransferDict
from .transfer_result import TransferResult, TransferResultDict
from .trigger_condition import TriggerCondition, TriggerConditionDict
from .unions import (
    ApiV3KlinesResponse,
    ApiV3KlinesResponseDict,
    ApiV3OpenOrdersResponse,
    ApiV3OpenOrdersResponseDict,
    ApiV3OrderResponse,
    ApiV3OrderResponseDict,
    ApiV3Ticker24HrResponse,
    ApiV3Ticker24HrResponseDict,
    ApiV3TickerBookTickerResponse,
    ApiV3TickerBookTickerResponseDict,
    ApiV3TickerPriceResponse,
    ApiV3TickerPriceResponseDict,
    ApiV3TickerTradingDayResponse,
    ApiV3TickerTradingDayResponseDict,
    ApiV3UiKlinesResponse,
    ApiV3UiKlinesResponseDict,
    SapiV1AccountSnapshotResponse,
    SapiV1AccountSnapshotResponseDict,
    SapiV1LoanRepayResponse,
    SapiV1LoanRepayResponseDict,
    SapiV1MarginOpenOrdersResponse,
    SapiV1MarginOpenOrdersResponseDict,
    SapiV1MarginOrderResponse,
    SapiV1MarginOrderResponseDict,
    SapiV2SubAccountFuturesAccountResponse,
    SapiV2SubAccountFuturesAccountResponseDict,
    SapiV2SubAccountFuturesAccountSummaryResponse,
    SapiV2SubAccountFuturesAccountSummaryResponseDict,
    SapiV2SubAccountFuturesPositionRiskResponse,
    SapiV2SubAccountFuturesPositionRiskResponseDict,
)
from .user_asset import UserAsset, UserAssetDict
from .user_asset_dribblet import UserAssetDribblet, UserAssetDribbletDict
from .user_asset_dribblet_detail import UserAssetDribbletDetail, UserAssetDribbletDetailDict
from .worker_data import WorkerData, WorkerDataDict

__all__ = [
    "enums",
    "unions",
    "Account",
    "AccountDict",
    "AccountProfit",
    "AccountProfitData",
    "AccountProfitDataDict",
    "AccountProfitDict",
    "AggTrade",
    "AggTradeDict",
    "ApiV3AccountCommissionResponse",
    "ApiV3AccountCommissionResponseDict",
    "ApiV3AllOrderListResponse",
    "ApiV3AllOrderListResponseDict",
    "ApiV3AvgPriceResponse",
    "ApiV3AvgPriceResponseDict",
    "ApiV3DepthResponse",
    "ApiV3DepthResponseDict",
    "ApiV3ExchangeInfoResponse",
    "ApiV3ExchangeInfoResponseDict",
    "ApiV3KlinesResponse",
    "ApiV3KlinesResponseDict",
    "ApiV3MyAllocationsResponse",
    "ApiV3MyAllocationsResponseDict",
    "ApiV3MyPreventedMatchesResponse",
    "ApiV3MyPreventedMatchesResponseDict",
    "ApiV3OpenOrderListResponse",
    "ApiV3OpenOrderListResponseDict",
    "ApiV3OpenOrdersResponse",
    "ApiV3OpenOrdersResponseDict",
    "ApiV3OrderCancelReplaceResponse",
    "ApiV3OrderCancelReplaceResponseDict",
    "ApiV3OrderListOcoResponse",
    "ApiV3OrderListOcoResponseDict",
    "ApiV3OrderListOtoResponse",
    "ApiV3OrderListOtoResponseDict",
    "ApiV3OrderListOtocoResponse",
    "ApiV3OrderListOtocoResponseDict",
    "ApiV3OrderListResponse",
    "ApiV3OrderListResponseDict",
    "ApiV3OrderResponse",
    "ApiV3OrderResponseDict",
    "ApiV3RateLimitOrderResponse",
    "ApiV3RateLimitOrderResponseDict",
    "ApiV3SorOrderResponse",
    "ApiV3SorOrderResponseDict",
    "ApiV3Ticker24HrResponse",
    "ApiV3Ticker24HrResponseDict",
    "ApiV3TickerBookTickerResponse",
    "ApiV3TickerBookTickerResponseDict",
    "ApiV3TickerPriceResponse",
    "ApiV3TickerPriceResponseDict",
    "ApiV3TickerResponse",
    "ApiV3TickerResponseDict",
    "ApiV3TickerTradingDayResponse",
    "ApiV3TickerTradingDayResponseDict",
    "ApiV3TimeResponse",
    "ApiV3TimeResponseDict",
    "ApiV3UiKlinesResponse",
    "ApiV3UiKlinesResponseDict",
    "ApiV3UserDataStreamResponse",
    "ApiV3UserDataStreamResponseDict",
    "Asset",
    "AssetAllocation",
    "AssetAllocationDict",
    "AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponse",
    "AssetAllocationSapiV1LendingAutoInvestIndexUserSummaryResponseDict",
    "AssetData",
    "AssetDataDict",
    "AssetDict",
    "AssetWithAsset",
    "AssetWithAssetDict",
    "Assets",
    "AssetsData",
    "AssetsDataDict",
    "AssetsDict",
    "AssetsSapiV1SubAccountFuturesAccountResponse",
    "AssetsSapiV1SubAccountFuturesAccountResponseDict",
    "AutoInvestAssetList",
    "AutoInvestAssetListDict",
    "Balance",
    "BalanceDict",
    "BalanceSapiV3SubAccountAssetsResponse",
    "BalanceSapiV3SubAccountAssetsResponseDict",
    "BaseAsset",
    "BaseAssetDict",
    "BnbBurnStatus",
    "BnbBurnStatusDict",
    "BookTicker",
    "BookTickerDict",
    "Bracket",
    "BracketDict",
    "Btcusdt",
    "BtcusdtDict",
    "CancelResponse",
    "CancelResponseDict",
    "CanceledMarginOrderDetail",
    "CanceledMarginOrderDetailDict",
    "Collateral",
    "CollateralDict",
    "CollateralInfo",
    "CollateralInfoDict",
    "CommissionRates",
    "CommissionRatesDict",
    "ConfigDetail",
    "ConfigDetailDict",
    "Ctr",
    "CtrDict",
    "CurrentBasket",
    "CurrentBasketDict",
    "Data",
    "DataDataSapiV1RebateTaxQueryResponse",
    "DataDataSapiV1RebateTaxQueryResponseDict",
    "DataDict",
    "DataSapiV1AccountApiTradingStatusResponse",
    "DataSapiV1AccountApiTradingStatusResponseDict",
    "DataSapiV1C2COrderMatchListUserOrderHistoryResponse",
    "DataSapiV1C2COrderMatchListUserOrderHistoryResponseDict",
    "DataSapiV1CopyTradingFuturesLeadSymbolResponse",
    "DataSapiV1CopyTradingFuturesLeadSymbolResponseDict",
    "DataSapiV1CopyTradingFuturesUserStatusResponse",
    "DataSapiV1CopyTradingFuturesUserStatusResponseDict",
    "DataSapiV1FiatOrdersResponse",
    "DataSapiV1FiatOrdersResponseDict",
    "DataSapiV1FiatPaymentsResponse",
    "DataSapiV1FiatPaymentsResponseDict",
    "DataSapiV1FuturesHistDataLinkResponse",
    "DataSapiV1FuturesHistDataLinkResponseDict",
    "DataSapiV1GiftcardBuyCodeTokenLimitResponse",
    "DataSapiV1GiftcardBuyCodeTokenLimitResponseDict",
    "DataSapiV1GiftcardRedeemCodeResponse",
    "DataSapiV1GiftcardRedeemCodeResponseDict",
    "DataSapiV1GiftcardVerifyResponse",
    "DataSapiV1GiftcardVerifyResponseDict",
    "DataSapiV1MarginIsolatedMarginDataResponse",
    "DataSapiV1MarginIsolatedMarginDataResponseDict",
    "DataSapiV1MiningHashTransferConfigDetailsListResponse",
    "DataSapiV1MiningHashTransferConfigDetailsListResponseDict",
    "DataSapiV1MiningHashTransferProfitDetailsResponse",
    "DataSapiV1MiningHashTransferProfitDetailsResponseDict",
    "DataSapiV1MiningPaymentListResponse",
    "DataSapiV1MiningPaymentListResponseDict",
    "DataSapiV1MiningPaymentOtherResponse",
    "DataSapiV1MiningPaymentOtherResponseDict",
    "DataSapiV1MiningPaymentUidResponse",
    "DataSapiV1MiningPaymentUidResponseDict",
    "DataSapiV1MiningPubAlgoListResponse",
    "DataSapiV1MiningPubAlgoListResponseDict",
    "DataSapiV1MiningPubCoinListResponse",
    "DataSapiV1MiningPubCoinListResponseDict",
    "DataSapiV1MiningStatisticsUserListResponse",
    "DataSapiV1MiningStatisticsUserListResponseDict",
    "DataSapiV1MiningStatisticsUserStatusResponse",
    "DataSapiV1MiningStatisticsUserStatusResponseDict",
    "DataSapiV1MiningWorkerDetailResponse",
    "DataSapiV1MiningWorkerDetailResponseDict",
    "DataSapiV1MiningWorkerListResponse",
    "DataSapiV1MiningWorkerListResponseDict",
    "DataSapiV1PayTransactionsResponse",
    "DataSapiV1PayTransactionsResponseDict",
    "DataSapiV1RebateTaxQueryResponse",
    "DataSapiV1RebateTaxQueryResponseDict",
    "DataSnapshotVo",
    "DataSnapshotVoDict",
    "DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse",
    "DataSnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict",
    "DataSnapshotVoSnapshotFutures",
    "DataSnapshotVoSnapshotFuturesDict",
    "DataWithReferenceNo",
    "DataWithReferenceNoDict",
    "DayTicker",
    "DayTickerDict",
    "DeliveryAccountSummaryResp",
    "DeliveryAccountSummaryRespDict",
    "DeliveryPositionRiskVo",
    "DeliveryPositionRiskVoDict",
    "Detail",
    "DetailDict",
    "DetailOneTimeTransactionTrade",
    "DetailOneTimeTransactionTradeDict",
    "DetailPlan",
    "DetailPlanDict",
    "DetailRow",
    "DetailRowDict",
    "DetailSapiV1LendingAutoInvestIndexUserSummaryResponse",
    "DetailSapiV1LendingAutoInvestIndexUserSummaryResponseDict",
    "DetailWithTargetAsset",
    "DetailWithTargetAssetDict",
    "Discount",
    "DiscountDict",
    "Error",
    "ErrorDict",
    "ErrorError",
    "ErrorErrorDict",
    "ExchangeRates",
    "ExchangeRatesDict",
    "Extend",
    "ExtendDict",
    "Fill",
    "FillApiV3SorOrderResponse",
    "FillApiV3SorOrderResponseDict",
    "FillDict",
    "Filter",
    "FilterDict",
    "FundsDetail",
    "FundsDetailDict",
    "FutureAccountResp",
    "FutureAccountRespDict",
    "FutureAccountSummaryResp",
    "FutureAccountSummaryRespDict",
    "FuturePositionRiskVo",
    "FuturePositionRiskVoDict",
    "HashrateData",
    "HashrateDataDict",
    "Holdings",
    "HoldingsDict",
    "Indicators",
    "IndicatorsDict",
    "IsolatedMarginAccountInfo",
    "IsolatedMarginAccountInfoDict",
    "ListModel",
    "ListModelDict",
    "ListSapiV1ConvertLimitQueryOpenOrdersResponse",
    "ListSapiV1ConvertLimitQueryOpenOrdersResponseDict",
    "ListSapiV1ConvertTradeFlowResponse",
    "ListSapiV1ConvertTradeFlowResponseDict",
    "ListSapiV1DciProductListResponse",
    "ListSapiV1DciProductListResponseDict",
    "ListSapiV1DciProductPositionsResponse",
    "ListSapiV1DciProductPositionsResponseDict",
    "ListSapiV1NftHistoryDepositResponse",
    "ListSapiV1NftHistoryDepositResponseDict",
    "ListSapiV1NftHistoryTransactionsResponse",
    "ListSapiV1NftHistoryTransactionsResponseDict",
    "ListSapiV1NftHistoryWithdrawResponse",
    "ListSapiV1NftHistoryWithdrawResponseDict",
    "ListSapiV1NftUserGetAssetResponse",
    "ListSapiV1NftUserGetAssetResponseDict",
    "ManagerSubTransferHistoryVo",
    "ManagerSubTransferHistoryVoDict",
    "ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponse",
    "ManagerSubTransferHistoryVoSapiV1ManagedSubaccountQueryTransLogResponseDict",
    "ManagerSubUserInfoVoList",
    "ManagerSubUserInfoVoListDict",
    "MarginOcoOrder",
    "MarginOcoOrderDict",
    "MarginOrder",
    "MarginOrderDetail",
    "MarginOrderDetailDict",
    "MarginOrderDict",
    "MarginOrderResponseAck",
    "MarginOrderResponseAckDict",
    "MarginOrderResponseFull",
    "MarginOrderResponseFullDict",
    "MarginOrderResponseResult",
    "MarginOrderResponseResultDict",
    "MarginTrade",
    "MarginTradeCoeffVo",
    "MarginTradeCoeffVoDict",
    "MarginTradeDict",
    "MarginTransferDetails",
    "MarginTransferDetailsDict",
    "MarginUserAssetVoList",
    "MarginUserAssetVoListDict",
    "MyTrade",
    "MyTradeDict",
    "NetworkList",
    "NetworkListDict",
    "NewOrderResponse",
    "NewOrderResponseDict",
    "OcoOrder",
    "OcoOrderDict",
    "Order",
    "OrderDetails",
    "OrderDetailsDict",
    "OrderDict",
    "OrderReport",
    "OrderReportApiV3OrderListOcoResponse",
    "OrderReportApiV3OrderListOcoResponseDict",
    "OrderReportDict",
    "OrderReportMarginOcoOrder",
    "OrderReportMarginOcoOrderDict",
    "OrderReportSapiV1MarginOrderOcoResponse",
    "OrderReportSapiV1MarginOrderOcoResponseDict",
    "OrderReportWithWorkingTime",
    "OrderReportWithWorkingTimeDict",
    "OrderReportWithoutOrigClientOrderId",
    "OrderReportWithoutOrigClientOrderIdDict",
    "OrderResponseAck",
    "OrderResponseAckDict",
    "OrderResponseFull",
    "OrderResponseFullDict",
    "OrderResponseResult",
    "OrderResponseResultDict",
    "OrderWithAlgoId",
    "OrderWithAlgoIdDict",
    "OrderWithAlgoIdWithoutPositionSide",
    "OrderWithAlgoIdWithoutPositionSideDict",
    "OrderWithoutOrigClientOrderId",
    "OrderWithoutOrigClientOrderIdDict",
    "OtherProfit",
    "OtherProfitDict",
    "PayerInfo",
    "PayerInfoDict",
    "Plan",
    "PlanDict",
    "PlanSapiV1LendingAutoInvestPlanIdResponse",
    "PlanSapiV1LendingAutoInvestPlanIdResponseDict",
    "Position",
    "PositionData",
    "PositionDataDict",
    "PositionDict",
    "PriceTicker",
    "PriceTickerDict",
    "Profit",
    "ProfitDict",
    "ProfitToday",
    "ProfitTodayDict",
    "ProfitTransferDetail",
    "ProfitTransferDetailDict",
    "ProfitYesterday",
    "ProfitYesterdayDict",
    "Quota",
    "QuotaDict",
    "QuoteAsset",
    "QuoteAssetDict",
    "RateLimit",
    "RateLimitDict",
    "ReceiverInfo",
    "ReceiverInfoDict",
    "RepaymentInfo",
    "RepaymentInfo2",
    "RepaymentInfo2Dict",
    "RepaymentInfoDict",
    "RoiAndDimensionTypeList",
    "RoiAndDimensionTypeListDict",
    "Row",
    "RowDict",
    "RowSapiV1AssetAssetDividendResponse",
    "RowSapiV1AssetAssetDividendResponseDict",
    "RowSapiV1AssetConvertTransferQueryByPageResponse",
    "RowSapiV1AssetConvertTransferQueryByPageResponseDict",
    "RowSapiV1AssetCustodyTransferHistoryResponse",
    "RowSapiV1AssetCustodyTransferHistoryResponseDict",
    "RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponse",
    "RowSapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict",
    "RowSapiV1AssetTransferResponse",
    "RowSapiV1AssetTransferResponseDict",
    "RowSapiV1EthStakingEthHistoryRateHistoryResponse",
    "RowSapiV1EthStakingEthHistoryRateHistoryResponseDict",
    "RowSapiV1EthStakingEthHistoryRedemptionHistoryResponse",
    "RowSapiV1EthStakingEthHistoryRedemptionHistoryResponseDict",
    "RowSapiV1EthStakingEthHistoryRewardsHistoryResponse",
    "RowSapiV1EthStakingEthHistoryRewardsHistoryResponseDict",
    "RowSapiV1EthStakingEthHistoryStakingHistoryResponse",
    "RowSapiV1EthStakingEthHistoryStakingHistoryResponseDict",
    "RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponse",
    "RowSapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict",
    "RowSapiV1FuturesTransferResponse",
    "RowSapiV1FuturesTransferResponseDict",
    "RowSapiV1LoanBorrowHistoryResponse",
    "RowSapiV1LoanBorrowHistoryResponseDict",
    "RowSapiV1LoanCollateralDataResponse",
    "RowSapiV1LoanCollateralDataResponseDict",
    "RowSapiV1LoanCustomizeMarginCallResponse",
    "RowSapiV1LoanCustomizeMarginCallResponseDict",
    "RowSapiV1LoanLoanableDataResponse",
    "RowSapiV1LoanLoanableDataResponseDict",
    "RowSapiV1LoanLtvAdjustmentHistoryResponse",
    "RowSapiV1LoanLtvAdjustmentHistoryResponseDict",
    "RowSapiV1LoanOngoingOrdersResponse",
    "RowSapiV1LoanOngoingOrdersResponseDict",
    "RowSapiV1LoanRepayHistoryResponse",
    "RowSapiV1LoanRepayHistoryResponseDict",
    "RowSapiV1LoanVipCollateralAccountResponse",
    "RowSapiV1LoanVipCollateralAccountResponseDict",
    "RowSapiV1LoanVipCollateralDataResponse",
    "RowSapiV1LoanVipCollateralDataResponseDict",
    "RowSapiV1LoanVipLoanableDataResponse",
    "RowSapiV1LoanVipLoanableDataResponseDict",
    "RowSapiV1LoanVipOngoingOrdersResponse",
    "RowSapiV1LoanVipOngoingOrdersResponseDict",
    "RowSapiV1LoanVipRepayHistoryResponse",
    "RowSapiV1LoanVipRepayHistoryResponseDict",
    "RowSapiV1LoanVipRequestDataResponse",
    "RowSapiV1LoanVipRequestDataResponseDict",
    "RowSapiV1MarginBorrowRepayResponse",
    "RowSapiV1MarginBorrowRepayResponseDict",
    "RowSapiV1MarginExchangeSmallLiabilityHistoryResponse",
    "RowSapiV1MarginExchangeSmallLiabilityHistoryResponseDict",
    "RowSapiV1MarginForceLiquidationRecResponse",
    "RowSapiV1MarginForceLiquidationRecResponseDict",
    "RowSapiV1MarginInterestHistoryResponse",
    "RowSapiV1MarginInterestHistoryResponseDict",
    "RowSapiV1MarginTransferResponse",
    "RowSapiV1MarginTransferResponseDict",
    "RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse",
    "RowSapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict",
    "RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponse",
    "RowSapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict",
    "RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse",
    "RowSapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict",
    "RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse",
    "RowSapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict",
    "RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse",
    "RowSapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict",
    "RowSapiV1SimpleEarnFlexibleListResponse",
    "RowSapiV1SimpleEarnFlexibleListResponseDict",
    "RowSapiV1SimpleEarnFlexiblePositionResponse",
    "RowSapiV1SimpleEarnFlexiblePositionResponseDict",
    "RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponse",
    "RowSapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict",
    "RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponse",
    "RowSapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict",
    "RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponse",
    "RowSapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict",
    "RowSapiV1SimpleEarnLockedListResponse",
    "RowSapiV1SimpleEarnLockedListResponseDict",
    "RowSapiV1SimpleEarnLockedPositionResponse",
    "RowSapiV1SimpleEarnLockedPositionResponseDict",
    "RowSapiV2LoanFlexibleBorrowHistoryResponse",
    "RowSapiV2LoanFlexibleBorrowHistoryResponseDict",
    "RowSapiV2LoanFlexibleCollateralDataResponse",
    "RowSapiV2LoanFlexibleCollateralDataResponseDict",
    "RowSapiV2LoanFlexibleLoanableDataResponse",
    "RowSapiV2LoanFlexibleLoanableDataResponseDict",
    "RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponse",
    "RowSapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict",
    "RowSapiV2LoanFlexibleOngoingOrdersResponse",
    "RowSapiV2LoanFlexibleOngoingOrdersResponseDict",
    "RowSapiV2LoanFlexibleRepayHistoryResponse",
    "RowSapiV2LoanFlexibleRepayHistoryResponseDict",
    "RowWithTime",
    "RowWithTimeDict",
    "SapiV1AccountApiRestrictionsResponse",
    "SapiV1AccountApiRestrictionsResponseDict",
    "SapiV1AccountApiTradingStatusResponse",
    "SapiV1AccountApiTradingStatusResponseDict",
    "SapiV1AccountInfoResponse",
    "SapiV1AccountInfoResponseDict",
    "SapiV1AccountSnapshotResponse",
    "SapiV1AccountSnapshotResponseDict",
    "SapiV1AccountStatusResponse",
    "SapiV1AccountStatusResponseDict",
    "SapiV1AlgoFuturesHistoricalOrdersResponse",
    "SapiV1AlgoFuturesHistoricalOrdersResponseDict",
    "SapiV1AlgoFuturesNewOrderTwapResponse",
    "SapiV1AlgoFuturesNewOrderTwapResponseDict",
    "SapiV1AlgoFuturesNewOrderVpResponse",
    "SapiV1AlgoFuturesNewOrderVpResponseDict",
    "SapiV1AlgoFuturesOpenOrdersResponse",
    "SapiV1AlgoFuturesOpenOrdersResponseDict",
    "SapiV1AlgoFuturesOrderResponse",
    "SapiV1AlgoFuturesOrderResponseDict",
    "SapiV1AlgoFuturesSubOrdersResponse",
    "SapiV1AlgoFuturesSubOrdersResponseDict",
    "SapiV1AlgoSpotHistoricalOrdersResponse",
    "SapiV1AlgoSpotHistoricalOrdersResponseDict",
    "SapiV1AlgoSpotNewOrderTwapResponse",
    "SapiV1AlgoSpotNewOrderTwapResponseDict",
    "SapiV1AlgoSpotOpenOrdersResponse",
    "SapiV1AlgoSpotOpenOrdersResponseDict",
    "SapiV1AlgoSpotOrderResponse",
    "SapiV1AlgoSpotOrderResponseDict",
    "SapiV1AlgoSpotSubOrdersResponse",
    "SapiV1AlgoSpotSubOrdersResponseDict",
    "SapiV1AssetAssetDetailResponse",
    "SapiV1AssetAssetDetailResponseDict",
    "SapiV1AssetAssetDividendResponse",
    "SapiV1AssetAssetDividendResponseDict",
    "SapiV1AssetConvertTransferQueryByPageResponse",
    "SapiV1AssetConvertTransferQueryByPageResponseDict",
    "SapiV1AssetConvertTransferResponse",
    "SapiV1AssetConvertTransferResponseDict",
    "SapiV1AssetCustodyTransferHistoryResponse",
    "SapiV1AssetCustodyTransferHistoryResponseDict",
    "SapiV1AssetDribbletResponse",
    "SapiV1AssetDribbletResponseDict",
    "SapiV1AssetDustBtcResponse",
    "SapiV1AssetDustBtcResponseDict",
    "SapiV1AssetDustResponse",
    "SapiV1AssetDustResponseDict",
    "SapiV1AssetGetFundingAssetResponse",
    "SapiV1AssetGetFundingAssetResponseDict",
    "SapiV1AssetLedgerTransferCloudMiningQueryByPageResponse",
    "SapiV1AssetLedgerTransferCloudMiningQueryByPageResponseDict",
    "SapiV1AssetTradeFeeResponse",
    "SapiV1AssetTradeFeeResponseDict",
    "SapiV1AssetTransferResponse",
    "SapiV1AssetTransferResponseDict",
    "SapiV1AssetTransferResponseUserUniversalTransferUserData",
    "SapiV1AssetTransferResponseUserUniversalTransferUserDataDict",
    "SapiV1AssetWalletBalanceResponse",
    "SapiV1AssetWalletBalanceResponseDict",
    "SapiV1BlvtRedeemRecordResponse",
    "SapiV1BlvtRedeemRecordResponseDict",
    "SapiV1BlvtRedeemResponse",
    "SapiV1BlvtRedeemResponseDict",
    "SapiV1BlvtSubscribeRecordResponse",
    "SapiV1BlvtSubscribeRecordResponseDict",
    "SapiV1BlvtSubscribeResponse",
    "SapiV1BlvtSubscribeResponseDict",
    "SapiV1BlvtTokenInfoResponse",
    "SapiV1BlvtTokenInfoResponseDict",
    "SapiV1BlvtUserLimitResponse",
    "SapiV1BlvtUserLimitResponseDict",
    "SapiV1C2COrderMatchListUserOrderHistoryResponse",
    "SapiV1C2COrderMatchListUserOrderHistoryResponseDict",
    "SapiV1CapitalConfigGetallResponse",
    "SapiV1CapitalConfigGetallResponseDict",
    "SapiV1CapitalContractConvertibleCoinsResponse",
    "SapiV1CapitalContractConvertibleCoinsResponseDict",
    "SapiV1CapitalDepositAddressListResponse",
    "SapiV1CapitalDepositAddressListResponseDict",
    "SapiV1CapitalDepositAddressResponse",
    "SapiV1CapitalDepositAddressResponseDict",
    "SapiV1CapitalDepositCreditApplyResponse",
    "SapiV1CapitalDepositCreditApplyResponseDict",
    "SapiV1CapitalDepositHisrecResponse",
    "SapiV1CapitalDepositHisrecResponseDict",
    "SapiV1CapitalDepositSubAddressResponse",
    "SapiV1CapitalDepositSubAddressResponseDict",
    "SapiV1CapitalDepositSubHisrecResponse",
    "SapiV1CapitalDepositSubHisrecResponseDict",
    "SapiV1CapitalWithdrawAddressListResponse",
    "SapiV1CapitalWithdrawAddressListResponseDict",
    "SapiV1CapitalWithdrawApplyResponse",
    "SapiV1CapitalWithdrawApplyResponseDict",
    "SapiV1CapitalWithdrawHistoryResponse",
    "SapiV1CapitalWithdrawHistoryResponseDict",
    "SapiV1ConvertAcceptQuoteResponse",
    "SapiV1ConvertAcceptQuoteResponseDict",
    "SapiV1ConvertAssetInfoResponse",
    "SapiV1ConvertAssetInfoResponseDict",
    "SapiV1ConvertExchangeInfoResponse",
    "SapiV1ConvertExchangeInfoResponseDict",
    "SapiV1ConvertGetQuoteResponse",
    "SapiV1ConvertGetQuoteResponseDict",
    "SapiV1ConvertLimitCancelOrderResponse",
    "SapiV1ConvertLimitCancelOrderResponseDict",
    "SapiV1ConvertLimitPlaceOrderResponse",
    "SapiV1ConvertLimitPlaceOrderResponseDict",
    "SapiV1ConvertLimitQueryOpenOrdersResponse",
    "SapiV1ConvertLimitQueryOpenOrdersResponseDict",
    "SapiV1ConvertOrderStatusResponse",
    "SapiV1ConvertOrderStatusResponseDict",
    "SapiV1ConvertTradeFlowResponse",
    "SapiV1ConvertTradeFlowResponseDict",
    "SapiV1CopyTradingFuturesLeadSymbolResponse",
    "SapiV1CopyTradingFuturesLeadSymbolResponseDict",
    "SapiV1CopyTradingFuturesUserStatusResponse",
    "SapiV1CopyTradingFuturesUserStatusResponseDict",
    "SapiV1DciProductAccountsResponse",
    "SapiV1DciProductAccountsResponseDict",
    "SapiV1DciProductAutoCompoundEditStatusResponse",
    "SapiV1DciProductAutoCompoundEditStatusResponseDict",
    "SapiV1DciProductListResponse",
    "SapiV1DciProductListResponseDict",
    "SapiV1DciProductPositionsResponse",
    "SapiV1DciProductPositionsResponseDict",
    "SapiV1DciProductSubscribeResponse",
    "SapiV1DciProductSubscribeResponseDict",
    "SapiV1EthStakingEthHistoryRateHistoryResponse",
    "SapiV1EthStakingEthHistoryRateHistoryResponseDict",
    "SapiV1EthStakingEthHistoryRedemptionHistoryResponse",
    "SapiV1EthStakingEthHistoryRedemptionHistoryResponseDict",
    "SapiV1EthStakingEthHistoryRewardsHistoryResponse",
    "SapiV1EthStakingEthHistoryRewardsHistoryResponseDict",
    "SapiV1EthStakingEthHistoryStakingHistoryResponse",
    "SapiV1EthStakingEthHistoryStakingHistoryResponseDict",
    "SapiV1EthStakingEthHistoryWbethRewardsHistoryResponse",
    "SapiV1EthStakingEthHistoryWbethRewardsHistoryResponseDict",
    "SapiV1EthStakingEthQuotaResponse",
    "SapiV1EthStakingEthQuotaResponseDict",
    "SapiV1EthStakingEthRedeemResponse",
    "SapiV1EthStakingEthRedeemResponseDict",
    "SapiV1EthStakingWbethHistoryUnwrapHistoryResponse",
    "SapiV1EthStakingWbethHistoryUnwrapHistoryResponseDict",
    "SapiV1EthStakingWbethHistoryWrapHistoryResponse",
    "SapiV1EthStakingWbethHistoryWrapHistoryResponseDict",
    "SapiV1EthStakingWbethWrapResponse",
    "SapiV1EthStakingWbethWrapResponseDict",
    "SapiV1FiatOrdersResponse",
    "SapiV1FiatOrdersResponseDict",
    "SapiV1FiatPaymentsResponse",
    "SapiV1FiatPaymentsResponseDict",
    "SapiV1FuturesHistDataLinkResponse",
    "SapiV1FuturesHistDataLinkResponseDict",
    "SapiV1FuturesTransferResponse",
    "SapiV1FuturesTransferResponseDict",
    "SapiV1FuturesTransferResponseGetFutureAccountTransactionHistoryListUserData",
    "SapiV1FuturesTransferResponseGetFutureAccountTransactionHistoryListUserDataDict",
    "SapiV1GiftcardBuyCodeResponse",
    "SapiV1GiftcardBuyCodeResponseDict",
    "SapiV1GiftcardBuyCodeTokenLimitResponse",
    "SapiV1GiftcardBuyCodeTokenLimitResponseDict",
    "SapiV1GiftcardCreateCodeResponse",
    "SapiV1GiftcardCreateCodeResponseDict",
    "SapiV1GiftcardCryptographyRsaPublicKeyResponse",
    "SapiV1GiftcardCryptographyRsaPublicKeyResponseDict",
    "SapiV1GiftcardRedeemCodeResponse",
    "SapiV1GiftcardRedeemCodeResponseDict",
    "SapiV1GiftcardVerifyResponse",
    "SapiV1GiftcardVerifyResponseDict",
    "SapiV1LendingAutoInvestAllAssetResponse",
    "SapiV1LendingAutoInvestAllAssetResponseDict",
    "SapiV1LendingAutoInvestHistoryListResponse",
    "SapiV1LendingAutoInvestHistoryListResponseDict",
    "SapiV1LendingAutoInvestIndexInfoResponse",
    "SapiV1LendingAutoInvestIndexInfoResponseDict",
    "SapiV1LendingAutoInvestIndexUserSummaryResponse",
    "SapiV1LendingAutoInvestIndexUserSummaryResponseDict",
    "SapiV1LendingAutoInvestOneOffResponse",
    "SapiV1LendingAutoInvestOneOffResponseDict",
    "SapiV1LendingAutoInvestOneOffStatusResponse",
    "SapiV1LendingAutoInvestOneOffStatusResponseDict",
    "SapiV1LendingAutoInvestPlanAddResponse",
    "SapiV1LendingAutoInvestPlanAddResponseDict",
    "SapiV1LendingAutoInvestPlanEditResponse",
    "SapiV1LendingAutoInvestPlanEditResponseDict",
    "SapiV1LendingAutoInvestPlanEditStatusResponse",
    "SapiV1LendingAutoInvestPlanEditStatusResponseDict",
    "SapiV1LendingAutoInvestPlanIdResponse",
    "SapiV1LendingAutoInvestPlanIdResponseDict",
    "SapiV1LendingAutoInvestPlanListResponse",
    "SapiV1LendingAutoInvestPlanListResponseDict",
    "SapiV1LendingAutoInvestRebalanceHistoryResponse",
    "SapiV1LendingAutoInvestRebalanceHistoryResponseDict",
    "SapiV1LendingAutoInvestRedeemHistoryResponse",
    "SapiV1LendingAutoInvestRedeemHistoryResponseDict",
    "SapiV1LendingAutoInvestRedeemResponse",
    "SapiV1LendingAutoInvestRedeemResponseDict",
    "SapiV1LendingAutoInvestSourceAssetListResponse",
    "SapiV1LendingAutoInvestSourceAssetListResponseDict",
    "SapiV1LendingAutoInvestTargetAssetListResponse",
    "SapiV1LendingAutoInvestTargetAssetListResponseDict",
    "SapiV1LendingAutoInvestTargetAssetRoiListResponse",
    "SapiV1LendingAutoInvestTargetAssetRoiListResponseDict",
    "SapiV1LendingCustomizedFixedPurchaseResponse",
    "SapiV1LendingCustomizedFixedPurchaseResponseDict",
    "SapiV1LendingPositionChangedResponse",
    "SapiV1LendingPositionChangedResponseDict",
    "SapiV1LendingProjectListResponse",
    "SapiV1LendingProjectListResponseDict",
    "SapiV1LendingProjectPositionListResponse",
    "SapiV1LendingProjectPositionListResponseDict",
    "SapiV1LoanAdjustLtvResponse",
    "SapiV1LoanAdjustLtvResponseDict",
    "SapiV1LoanBorrowHistoryResponse",
    "SapiV1LoanBorrowHistoryResponseDict",
    "SapiV1LoanBorrowResponse",
    "SapiV1LoanBorrowResponseDict",
    "SapiV1LoanCollateralDataResponse",
    "SapiV1LoanCollateralDataResponseDict",
    "SapiV1LoanCustomizeMarginCallResponse",
    "SapiV1LoanCustomizeMarginCallResponseDict",
    "SapiV1LoanIncomeResponse",
    "SapiV1LoanIncomeResponseDict",
    "SapiV1LoanLoanableDataResponse",
    "SapiV1LoanLoanableDataResponseDict",
    "SapiV1LoanLtvAdjustmentHistoryResponse",
    "SapiV1LoanLtvAdjustmentHistoryResponseDict",
    "SapiV1LoanOngoingOrdersResponse",
    "SapiV1LoanOngoingOrdersResponseDict",
    "SapiV1LoanRepayCollateralRateResponse",
    "SapiV1LoanRepayCollateralRateResponseDict",
    "SapiV1LoanRepayHistoryResponse",
    "SapiV1LoanRepayHistoryResponseDict",
    "SapiV1LoanRepayResponse",
    "SapiV1LoanRepayResponseDict",
    "SapiV1LoanVipBorrowResponse",
    "SapiV1LoanVipBorrowResponseDict",
    "SapiV1LoanVipCollateralAccountResponse",
    "SapiV1LoanVipCollateralAccountResponseDict",
    "SapiV1LoanVipCollateralDataResponse",
    "SapiV1LoanVipCollateralDataResponseDict",
    "SapiV1LoanVipLoanableDataResponse",
    "SapiV1LoanVipLoanableDataResponseDict",
    "SapiV1LoanVipOngoingOrdersResponse",
    "SapiV1LoanVipOngoingOrdersResponseDict",
    "SapiV1LoanVipRenewResponse",
    "SapiV1LoanVipRenewResponseDict",
    "SapiV1LoanVipRepayHistoryResponse",
    "SapiV1LoanVipRepayHistoryResponseDict",
    "SapiV1LoanVipRepayResponse",
    "SapiV1LoanVipRepayResponseDict",
    "SapiV1LoanVipRequestDataResponse",
    "SapiV1LoanVipRequestDataResponseDict",
    "SapiV1LoanVipRequestInterestRateResponse",
    "SapiV1LoanVipRequestInterestRateResponseDict",
    "SapiV1ManagedSubaccountAccountSnapshotResponse",
    "SapiV1ManagedSubaccountAccountSnapshotResponseDict",
    "SapiV1ManagedSubaccountAssetResponse",
    "SapiV1ManagedSubaccountAssetResponseDict",
    "SapiV1ManagedSubaccountDepositAddressResponse",
    "SapiV1ManagedSubaccountDepositAddressResponseDict",
    "SapiV1ManagedSubaccountDepositResponse",
    "SapiV1ManagedSubaccountDepositResponseDict",
    "SapiV1ManagedSubaccountFetchFutureAssetResponse",
    "SapiV1ManagedSubaccountFetchFutureAssetResponseDict",
    "SapiV1ManagedSubaccountInfoResponse",
    "SapiV1ManagedSubaccountInfoResponseDict",
    "SapiV1ManagedSubaccountMarginAssetResponse",
    "SapiV1ManagedSubaccountMarginAssetResponseDict",
    "SapiV1ManagedSubaccountQueryTransLogForInvestorResponse",
    "SapiV1ManagedSubaccountQueryTransLogForInvestorResponseDict",
    "SapiV1ManagedSubaccountQueryTransLogForTradeParentResponse",
    "SapiV1ManagedSubaccountQueryTransLogForTradeParentResponseDict",
    "SapiV1ManagedSubaccountQueryTransLogResponse",
    "SapiV1ManagedSubaccountQueryTransLogResponseDict",
    "SapiV1ManagedSubaccountWithdrawResponse",
    "SapiV1ManagedSubaccountWithdrawResponseDict",
    "SapiV1MarginAccountResponse",
    "SapiV1MarginAccountResponseDict",
    "SapiV1MarginAllAssetsResponse",
    "SapiV1MarginAllAssetsResponseDict",
    "SapiV1MarginAllOrderListResponse",
    "SapiV1MarginAllOrderListResponseDict",
    "SapiV1MarginAllPairsResponse",
    "SapiV1MarginAllPairsResponseDict",
    "SapiV1MarginAvailableInventoryResponse",
    "SapiV1MarginAvailableInventoryResponseDict",
    "SapiV1MarginBorrowRepayResponse",
    "SapiV1MarginBorrowRepayResponseDict",
    "SapiV1MarginBorrowRepayResponseQueryBorrowRepayRecordsInMarginAccountUserData",
    "SapiV1MarginBorrowRepayResponseQueryBorrowRepayRecordsInMarginAccountUserDataDict",
    "SapiV1MarginCapitalFlowResponse",
    "SapiV1MarginCapitalFlowResponseDict",
    "SapiV1MarginCrossMarginCollateralRatioResponse",
    "SapiV1MarginCrossMarginCollateralRatioResponseDict",
    "SapiV1MarginCrossMarginDataResponse",
    "SapiV1MarginCrossMarginDataResponseDict",
    "SapiV1MarginDelistScheduleResponse",
    "SapiV1MarginDelistScheduleResponseDict",
    "SapiV1MarginExchangeSmallLiabilityHistoryResponse",
    "SapiV1MarginExchangeSmallLiabilityHistoryResponseDict",
    "SapiV1MarginExchangeSmallLiabilityResponse",
    "SapiV1MarginExchangeSmallLiabilityResponseDict",
    "SapiV1MarginForceLiquidationRecResponse",
    "SapiV1MarginForceLiquidationRecResponseDict",
    "SapiV1MarginInterestHistoryResponse",
    "SapiV1MarginInterestHistoryResponseDict",
    "SapiV1MarginInterestRateHistoryResponse",
    "SapiV1MarginInterestRateHistoryResponseDict",
    "SapiV1MarginIsolatedAccountLimitResponse",
    "SapiV1MarginIsolatedAccountLimitResponseDict",
    "SapiV1MarginIsolatedAccountResponse",
    "SapiV1MarginIsolatedAccountResponseDict",
    "SapiV1MarginIsolatedAllPairsResponse",
    "SapiV1MarginIsolatedAllPairsResponseDict",
    "SapiV1MarginIsolatedMarginDataResponse",
    "SapiV1MarginIsolatedMarginDataResponseDict",
    "SapiV1MarginIsolatedMarginTierResponse",
    "SapiV1MarginIsolatedMarginTierResponseDict",
    "SapiV1MarginLeverageBracketResponse",
    "SapiV1MarginLeverageBracketResponseDict",
    "SapiV1MarginManualLiquidationResponse",
    "SapiV1MarginManualLiquidationResponseDict",
    "SapiV1MarginMaxBorrowableResponse",
    "SapiV1MarginMaxBorrowableResponseDict",
    "SapiV1MarginMaxLeverageResponse",
    "SapiV1MarginMaxLeverageResponseDict",
    "SapiV1MarginMaxTransferableResponse",
    "SapiV1MarginMaxTransferableResponseDict",
    "SapiV1MarginNextHourlyInterestRateResponse",
    "SapiV1MarginNextHourlyInterestRateResponseDict",
    "SapiV1MarginOpenOrderListResponse",
    "SapiV1MarginOpenOrderListResponseDict",
    "SapiV1MarginOpenOrdersResponse",
    "SapiV1MarginOpenOrdersResponseDict",
    "SapiV1MarginOrderListResponse",
    "SapiV1MarginOrderListResponseDict",
    "SapiV1MarginOrderOcoResponse",
    "SapiV1MarginOrderOcoResponseDict",
    "SapiV1MarginOrderOtoResponse",
    "SapiV1MarginOrderOtoResponseDict",
    "SapiV1MarginOrderOtocoResponse",
    "SapiV1MarginOrderOtocoResponseDict",
    "SapiV1MarginOrderResponse",
    "SapiV1MarginOrderResponseDict",
    "SapiV1MarginPriceIndexResponse",
    "SapiV1MarginPriceIndexResponseDict",
    "SapiV1MarginRateLimitOrderResponse",
    "SapiV1MarginRateLimitOrderResponseDict",
    "SapiV1MarginTradeCoeffResponse",
    "SapiV1MarginTradeCoeffResponseDict",
    "SapiV1MarginTransferResponse",
    "SapiV1MarginTransferResponseDict",
    "SapiV1MiningHashTransferConfigCancelResponse",
    "SapiV1MiningHashTransferConfigCancelResponseDict",
    "SapiV1MiningHashTransferConfigDetailsListResponse",
    "SapiV1MiningHashTransferConfigDetailsListResponseDict",
    "SapiV1MiningHashTransferConfigResponse",
    "SapiV1MiningHashTransferConfigResponseDict",
    "SapiV1MiningHashTransferProfitDetailsResponse",
    "SapiV1MiningHashTransferProfitDetailsResponseDict",
    "SapiV1MiningPaymentListResponse",
    "SapiV1MiningPaymentListResponseDict",
    "SapiV1MiningPaymentOtherResponse",
    "SapiV1MiningPaymentOtherResponseDict",
    "SapiV1MiningPaymentUidResponse",
    "SapiV1MiningPaymentUidResponseDict",
    "SapiV1MiningPubAlgoListResponse",
    "SapiV1MiningPubAlgoListResponseDict",
    "SapiV1MiningPubCoinListResponse",
    "SapiV1MiningPubCoinListResponseDict",
    "SapiV1MiningStatisticsUserListResponse",
    "SapiV1MiningStatisticsUserListResponseDict",
    "SapiV1MiningStatisticsUserStatusResponse",
    "SapiV1MiningStatisticsUserStatusResponseDict",
    "SapiV1MiningWorkerDetailResponse",
    "SapiV1MiningWorkerDetailResponseDict",
    "SapiV1MiningWorkerListResponse",
    "SapiV1MiningWorkerListResponseDict",
    "SapiV1NftHistoryDepositResponse",
    "SapiV1NftHistoryDepositResponseDict",
    "SapiV1NftHistoryTransactionsResponse",
    "SapiV1NftHistoryTransactionsResponseDict",
    "SapiV1NftHistoryWithdrawResponse",
    "SapiV1NftHistoryWithdrawResponseDict",
    "SapiV1NftUserGetAssetResponse",
    "SapiV1NftUserGetAssetResponseDict",
    "SapiV1PayTransactionsResponse",
    "SapiV1PayTransactionsResponseDict",
    "SapiV1PortfolioAccountResponse",
    "SapiV1PortfolioAccountResponseDict",
    "SapiV1PortfolioAssetCollectionResponse",
    "SapiV1PortfolioAssetCollectionResponseDict",
    "SapiV1PortfolioAssetIndexPriceResponse",
    "SapiV1PortfolioAssetIndexPriceResponseDict",
    "SapiV1PortfolioAutoCollectionResponse",
    "SapiV1PortfolioAutoCollectionResponseDict",
    "SapiV1PortfolioBnbTransferResponse",
    "SapiV1PortfolioBnbTransferResponseDict",
    "SapiV1PortfolioCollateralRateResponse",
    "SapiV1PortfolioCollateralRateResponseDict",
    "SapiV1PortfolioInterestHistoryResponse",
    "SapiV1PortfolioInterestHistoryResponseDict",
    "SapiV1PortfolioMarginAssetLeverageResponse",
    "SapiV1PortfolioMarginAssetLeverageResponseDict",
    "SapiV1PortfolioPmLoanResponse",
    "SapiV1PortfolioPmLoanResponseDict",
    "SapiV1PortfolioRepayFuturesNegativeBalanceResponse",
    "SapiV1PortfolioRepayFuturesNegativeBalanceResponseDict",
    "SapiV1PortfolioRepayFuturesSwitchResponse",
    "SapiV1PortfolioRepayFuturesSwitchResponseDict",
    "SapiV1PortfolioRepayFuturesSwitchResponseGetAutoRepayFuturesStatusUserData",
    "SapiV1PortfolioRepayFuturesSwitchResponseGetAutoRepayFuturesStatusUserDataDict",
    "SapiV1PortfolioRepayResponse",
    "SapiV1PortfolioRepayResponseDict",
    "SapiV1RebateTaxQueryResponse",
    "SapiV1RebateTaxQueryResponseDict",
    "SapiV1SimpleEarnAccountResponse",
    "SapiV1SimpleEarnAccountResponseDict",
    "SapiV1SimpleEarnFlexibleHistoryCollateralRecordResponse",
    "SapiV1SimpleEarnFlexibleHistoryCollateralRecordResponseDict",
    "SapiV1SimpleEarnFlexibleHistoryRateHistoryResponse",
    "SapiV1SimpleEarnFlexibleHistoryRateHistoryResponseDict",
    "SapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponse",
    "SapiV1SimpleEarnFlexibleHistoryRedemptionRecordResponseDict",
    "SapiV1SimpleEarnFlexibleHistoryRewardsRecordResponse",
    "SapiV1SimpleEarnFlexibleHistoryRewardsRecordResponseDict",
    "SapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponse",
    "SapiV1SimpleEarnFlexibleHistorySubscriptionRecordResponseDict",
    "SapiV1SimpleEarnFlexibleListResponse",
    "SapiV1SimpleEarnFlexibleListResponseDict",
    "SapiV1SimpleEarnFlexiblePersonalLeftQuotaResponse",
    "SapiV1SimpleEarnFlexiblePersonalLeftQuotaResponseDict",
    "SapiV1SimpleEarnFlexiblePositionResponse",
    "SapiV1SimpleEarnFlexiblePositionResponseDict",
    "SapiV1SimpleEarnFlexibleRedeemResponse",
    "SapiV1SimpleEarnFlexibleRedeemResponseDict",
    "SapiV1SimpleEarnFlexibleSetAutoSubscribeResponse",
    "SapiV1SimpleEarnFlexibleSetAutoSubscribeResponseDict",
    "SapiV1SimpleEarnFlexibleSubscribeResponse",
    "SapiV1SimpleEarnFlexibleSubscribeResponseDict",
    "SapiV1SimpleEarnFlexibleSubscriptionPreviewResponse",
    "SapiV1SimpleEarnFlexibleSubscriptionPreviewResponseDict",
    "SapiV1SimpleEarnLockedHistoryRedemptionRecordResponse",
    "SapiV1SimpleEarnLockedHistoryRedemptionRecordResponseDict",
    "SapiV1SimpleEarnLockedHistoryRewardsRecordResponse",
    "SapiV1SimpleEarnLockedHistoryRewardsRecordResponseDict",
    "SapiV1SimpleEarnLockedHistorySubscriptionRecordResponse",
    "SapiV1SimpleEarnLockedHistorySubscriptionRecordResponseDict",
    "SapiV1SimpleEarnLockedListResponse",
    "SapiV1SimpleEarnLockedListResponseDict",
    "SapiV1SimpleEarnLockedPersonalLeftQuotaResponse",
    "SapiV1SimpleEarnLockedPersonalLeftQuotaResponseDict",
    "SapiV1SimpleEarnLockedPositionResponse",
    "SapiV1SimpleEarnLockedPositionResponseDict",
    "SapiV1SimpleEarnLockedRedeemResponse",
    "SapiV1SimpleEarnLockedRedeemResponseDict",
    "SapiV1SimpleEarnLockedSetAutoSubscribeResponse",
    "SapiV1SimpleEarnLockedSetAutoSubscribeResponseDict",
    "SapiV1SimpleEarnLockedSetRedeemOptionResponse",
    "SapiV1SimpleEarnLockedSetRedeemOptionResponseDict",
    "SapiV1SimpleEarnLockedSubscribeResponse",
    "SapiV1SimpleEarnLockedSubscribeResponseDict",
    "SapiV1SimpleEarnLockedSubscriptionPreviewResponse",
    "SapiV1SimpleEarnLockedSubscriptionPreviewResponseDict",
    "SapiV1SpotDelistScheduleResponse",
    "SapiV1SpotDelistScheduleResponseDict",
    "SapiV1SubAccountBlvtEnableResponse",
    "SapiV1SubAccountBlvtEnableResponseDict",
    "SapiV1SubAccountEoptionsEnableResponse",
    "SapiV1SubAccountEoptionsEnableResponseDict",
    "SapiV1SubAccountFuturesAccountResponse",
    "SapiV1SubAccountFuturesAccountResponseDict",
    "SapiV1SubAccountFuturesAccountSummaryResponse",
    "SapiV1SubAccountFuturesAccountSummaryResponseDict",
    "SapiV1SubAccountFuturesEnableResponse",
    "SapiV1SubAccountFuturesEnableResponseDict",
    "SapiV1SubAccountFuturesInternalTransferResponse",
    "SapiV1SubAccountFuturesInternalTransferResponseDict",
    "SapiV1SubAccountFuturesInternalTransferResponseVariantVfyznh",
    "SapiV1SubAccountFuturesInternalTransferResponseVariantVfyznhDict",
    "SapiV1SubAccountFuturesPositionRiskResponse",
    "SapiV1SubAccountFuturesPositionRiskResponseDict",
    "SapiV1SubAccountFuturesTransferResponse",
    "SapiV1SubAccountFuturesTransferResponseDict",
    "SapiV1SubAccountListResponse",
    "SapiV1SubAccountListResponseDict",
    "SapiV1SubAccountMarginAccountResponse",
    "SapiV1SubAccountMarginAccountResponseDict",
    "SapiV1SubAccountMarginAccountSummaryResponse",
    "SapiV1SubAccountMarginAccountSummaryResponseDict",
    "SapiV1SubAccountMarginEnableResponse",
    "SapiV1SubAccountMarginEnableResponseDict",
    "SapiV1SubAccountMarginTransferResponse",
    "SapiV1SubAccountMarginTransferResponseDict",
    "SapiV1SubAccountSpotSummaryResponse",
    "SapiV1SubAccountSpotSummaryResponseDict",
    "SapiV1SubAccountStatusResponse",
    "SapiV1SubAccountStatusResponseDict",
    "SapiV1SubAccountSubAccountApiIpRestrictionIpListResponse",
    "SapiV1SubAccountSubAccountApiIpRestrictionIpListResponseDict",
    "SapiV1SubAccountSubAccountApiIpRestrictionResponse",
    "SapiV1SubAccountSubAccountApiIpRestrictionResponseDict",
    "SapiV1SubAccountSubTransferHistoryResponse",
    "SapiV1SubAccountSubTransferHistoryResponseDict",
    "SapiV1SubAccountTransactionStatisticsResponse",
    "SapiV1SubAccountTransactionStatisticsResponseDict",
    "SapiV1SubAccountTransferSubToMasterResponse",
    "SapiV1SubAccountTransferSubToMasterResponseDict",
    "SapiV1SubAccountTransferSubToSubResponse",
    "SapiV1SubAccountTransferSubToSubResponseDict",
    "SapiV1SubAccountTransferSubUserHistoryResponse",
    "SapiV1SubAccountTransferSubUserHistoryResponseDict",
    "SapiV1SubAccountUniversalTransferResponse",
    "SapiV1SubAccountUniversalTransferResponseDict",
    "SapiV1SubAccountUniversalTransferResponseUniversalTransferForMasterAccount",
    "SapiV1SubAccountUniversalTransferResponseUniversalTransferForMasterAccountDict",
    "SapiV1SubAccountVirtualSubAccountResponse",
    "SapiV1SubAccountVirtualSubAccountResponseDict",
    "SapiV1SystemStatusResponse",
    "SapiV1SystemStatusResponseDict",
    "SapiV1UserDataStreamIsolatedResponse",
    "SapiV1UserDataStreamIsolatedResponseDict",
    "SapiV1UserDataStreamResponse",
    "SapiV1UserDataStreamResponseDict",
    "SapiV2EthStakingAccountResponse",
    "SapiV2EthStakingAccountResponseDict",
    "SapiV2EthStakingEthStakeResponse",
    "SapiV2EthStakingEthStakeResponseDict",
    "SapiV2LoanFlexibleAdjustLtvResponse",
    "SapiV2LoanFlexibleAdjustLtvResponseDict",
    "SapiV2LoanFlexibleBorrowHistoryResponse",
    "SapiV2LoanFlexibleBorrowHistoryResponseDict",
    "SapiV2LoanFlexibleBorrowResponse",
    "SapiV2LoanFlexibleBorrowResponseDict",
    "SapiV2LoanFlexibleCollateralDataResponse",
    "SapiV2LoanFlexibleCollateralDataResponseDict",
    "SapiV2LoanFlexibleLoanableDataResponse",
    "SapiV2LoanFlexibleLoanableDataResponseDict",
    "SapiV2LoanFlexibleLtvAdjustmentHistoryResponse",
    "SapiV2LoanFlexibleLtvAdjustmentHistoryResponseDict",
    "SapiV2LoanFlexibleOngoingOrdersResponse",
    "SapiV2LoanFlexibleOngoingOrdersResponseDict",
    "SapiV2LoanFlexibleRepayHistoryResponse",
    "SapiV2LoanFlexibleRepayHistoryResponseDict",
    "SapiV2LoanFlexibleRepayResponse",
    "SapiV2LoanFlexibleRepayResponseDict",
    "SapiV2PortfolioCollateralRateResponse",
    "SapiV2PortfolioCollateralRateResponseDict",
    "SapiV2SubAccountFuturesAccountResponse",
    "SapiV2SubAccountFuturesAccountResponseDict",
    "SapiV2SubAccountFuturesAccountSummaryResponse",
    "SapiV2SubAccountFuturesAccountSummaryResponseDict",
    "SapiV2SubAccountFuturesPositionRiskResponse",
    "SapiV2SubAccountFuturesPositionRiskResponseDict",
    "SapiV2SubAccountSubAccountApiIpRestrictionResponse",
    "SapiV2SubAccountSubAccountApiIpRestrictionResponseDict",
    "SapiV3AssetGetUserAssetResponse",
    "SapiV3AssetGetUserAssetResponseDict",
    "SapiV3SubAccountAssetsResponse",
    "SapiV3SubAccountAssetsResponseDict",
    "SapiV4SubAccountAssetsResponse",
    "SapiV4SubAccountAssetsResponseDict",
    "SnapshotFutures",
    "SnapshotFuturesDict",
    "SnapshotMargin",
    "SnapshotMarginDict",
    "SnapshotSpot",
    "SnapshotSpotDict",
    "SnapshotVo",
    "SnapshotVoDict",
    "SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponse",
    "SnapshotVoSapiV1ManagedSubaccountFetchFutureAssetResponseDict",
    "SnapshotVoSnapshotFutures",
    "SnapshotVoSnapshotFuturesDict",
    "SnapshotVoSnapshotMargin",
    "SnapshotVoSnapshotMarginDict",
    "SourceAsset",
    "SourceAssetDict",
    "SpotSubUserAssetBtcVoList",
    "SpotSubUserAssetBtcVoListDict",
    "StandardCommission",
    "StandardCommissionDict",
    "SubAccount",
    "SubAccountCoinFuturesDetails",
    "SubAccountCoinFuturesDetailsDict",
    "SubAccountCoinFuturesPositionRisk",
    "SubAccountCoinFuturesPositionRiskDict",
    "SubAccountCoinFuturesSummary",
    "SubAccountCoinFuturesSummaryDict",
    "SubAccountDict",
    "SubAccountList",
    "SubAccountListDeliveryAccountSummaryResp",
    "SubAccountListDeliveryAccountSummaryRespDict",
    "SubAccountListDict",
    "SubAccountListSapiV1SubAccountFuturesAccountSummaryResponse",
    "SubAccountListSapiV1SubAccountFuturesAccountSummaryResponseDict",
    "SubAccountListSapiV1SubAccountMarginAccountSummaryResponse",
    "SubAccountListSapiV1SubAccountMarginAccountSummaryResponseDict",
    "SubAccountUsdtFuturesDetails",
    "SubAccountUsdtFuturesDetailsDict",
    "SubAccountUsdtFuturesPositionRisk",
    "SubAccountUsdtFuturesPositionRiskDict",
    "SubAccountUsdtFuturesSummary",
    "SubAccountUsdtFuturesSummaryDict",
    "SubOrder",
    "SubOrderDict",
    "SubOrderSapiV1AlgoSpotSubOrdersResponse",
    "SubOrderSapiV1AlgoSpotSubOrdersResponseDict",
    "Symbol",
    "SymbolDict",
    "TaxCommission",
    "TaxCommissionDict",
    "Ticker",
    "TickerDict",
    "TierAnnualPercentageRate",
    "TierAnnualPercentageRateDict",
    "Token",
    "TokenDict",
    "Trade",
    "TradeDict",
    "TradeInfoVo",
    "TradeInfoVoDict",
    "Transaction",
    "TransactionDetail",
    "TransactionDetailDict",
    "TransactionDict",
    "Transfer",
    "TransferDict",
    "TransferResult",
    "TransferResultDict",
    "TriggerCondition",
    "TriggerConditionDict",
    "UserAsset",
    "UserAssetDict",
    "UserAssetDribblet",
    "UserAssetDribbletDetail",
    "UserAssetDribbletDetailDict",
    "UserAssetDribbletDict",
    "WorkerData",
    "WorkerDataDict",
]
